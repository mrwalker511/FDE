# B9. Capstone: a preflight check for customer environments

*[Bash track](README.md) · Week 13 · Previous: [B8](b8-processes-portability.md)*

**Goal:** a preflight script in your own starter kit that checks a customer's machine before you install anything: the tools and versions you need, the settings (without printing secrets), disk space, folders you can write to, and the endpoints you're allowed to reach. It has tests, passes ShellCheck, runs in CI, and you've run it in a clean container the way it would meet a customer's server. It uses every earlier module.

## Why a preflight

The slowest part of an install at a customer is finding out, one failure at a time, what their machine doesn't have: Docker is a version too old, the API key isn't set, the data disk is full, the firewall blocks the endpoint. A preflight finds all of it in one run, before anything changes, and gives their engineer a list to fix. In Kestrel's case, Priya Raman's requirements include "outbound traffic only to approved endpoints" ([personas](../../discovery/mock-customer/personas.md#priya-raman-director-of-information-security-it-and-security)), and the last vendor's bot failed its audit partly because of "a password stored in a script". A preflight that proves the approved endpoints answer, and that checks secrets exist without ever printing them, is exactly the kind of thing that earns a security team's trust.

It's also a good fit for Bash, even at around 180 lines, past the 100-line point where Google's guide says to switch languages (B8): it runs before anything else is installed, so it can't count on Python being there.

## Steps

Do them in order. Tick a box when its **Done when** line is true.

- [ ] **1. Write the preflight from its tests** (long)  
  Open [`toolkit-bash/exercises/09_preflight/preflight.sh`](../../toolkit-bash/exercises/09_preflight/preflight.sh). Its header is the spec: five kinds of check read from a file, one result line each, a summary, and exit statuses 0, 1 and 2. Start from the [production template](../../toolkit-bash/templates/script.sh), and reuse your own code: the variable-name check and indirect expansion from 05, the careful line reading from 04.

  ```bash
  cd ~/code/FDE/toolkit-bash
  ./run-tests.sh 09_preflight
  shellcheck exercises/09_preflight/preflight.sh
  ```

  **Done when:** `13 passed, 0 failed`, and ShellCheck prints nothing.

- [ ] **2. Compare with the kit's version** (short)  
  Read [`bin/preflight.sh`](../../toolkit-bash/bin/preflight.sh). Look in particular at `version_ge`, which compares versions part by part so that 2.10 beats 2.9, and at how `main` reads and checks the whole file before running any check.  
  **Done when:** your field notes have one thing the kit's version does better and one thing yours does better.

- [ ] **3. Put it in your starter kit, with a checks file** (medium)  
  Copy your preflight and your `fetch.sh` from B7 into the kit, then write the checks for a real deploy, say the patient summaries from week 11:

  ```bash
  cd ~/code/fde-starter
  cp ~/code/FDE/toolkit-bash/exercises/09_preflight/preflight.sh scripts/preflight.sh
  cp ~/code/FDE/toolkit-bash/exercises/07_fetch/fetch.sh scripts/fetch.sh
  chmod +x scripts/*.sh
  ```

  ```text
  # preflight.checks: what the patient summaries deploy needs
  tool docker 24.0
  tool uv
  tool git 2.30
  env ANTHROPIC_API_KEY        # checked, never printed
  disk . 2048                  # the image and data need about 2 GB
  writable .
  url https://api.anthropic.com
  ```

  Save that as `preflight.checks` in the kit, change the lines to match what your deploy really needs, and run `scripts/preflight.sh preflight.checks`.  
  **Done when:** it passes on your machine, and making it fail on purpose (unset the key, or ask for `tool docker 99`) gives exit status 1 and a clear FAIL line.

- [ ] **4. Test it with the kit's own tests** (medium)  
  Your kit's tests run with pytest, so test the script from there too. Add `tests/test_preflight.py`:

  ```python
  """Tests for scripts/preflight.sh, run by pytest with the rest of the kit's tests."""

  import os
  import subprocess
  from pathlib import Path

  SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "preflight.sh"


  def preflight(tmp_path: Path, checks: str, **env: str) -> subprocess.CompletedProcess[str]:
      checks_file = tmp_path / "checks.txt"
      checks_file.write_text(checks)
      run_env = {k: v for k, v in os.environ.items() if not k.startswith("FDE_TEST_")}
      return subprocess.run(
          ["bash", str(SCRIPT), str(checks_file)],
          capture_output=True,
          text=True,
          env={**run_env, **env},
          check=False,
      )


  def test_set_variable_passes_and_is_not_printed(tmp_path: Path) -> None:
      result = preflight(tmp_path, "env FDE_TEST_KEY\n", FDE_TEST_KEY="sk-must-not-appear")
      assert result.returncode == 0
      assert "sk-must-not-appear" not in result.stdout + result.stderr


  def test_missing_variable_fails(tmp_path: Path) -> None:
      result = preflight(tmp_path, "env FDE_TEST_MISSING\n")
      assert result.returncode == 1
      assert "FAIL" in result.stdout


  def test_unknown_check_is_a_usage_error(tmp_path: Path) -> None:
      result = preflight(tmp_path, "service nginx\n")
      assert result.returncode == 2
      assert "line 1" in result.stderr
  ```

  Add at least two tests of your own, such as a fake `docker` on `PATH` that prints an old version (the exercise's tests show how).  
  **Done when:** `make check` passes in the kit with the new tests in it.

- [ ] **5. Lint the kit's scripts in CI** (short)  
  Add a target to the kit's `Makefile` (the recipe line starts with a tab):

  ```make
  lint-sh:
  	shellcheck scripts/*.sh
  ```

  And two steps to `.github/workflows/check.yml`, after the checkout step:

  ```yaml
        - run: sudo apt-get update && sudo apt-get install -y shellcheck
        - run: make lint-sh
  ```

  **Done when:** `make lint-sh` passes locally and the check is green on GitHub. If GitHub's checks don't run on your account, run both `make` targets by hand before every merge, as the [setup details](../00-before-you-start.md#githubs-automatic-checks) say.

- [ ] **6. Run it on a machine that isn't yours** (medium)  
  A fresh container is the closest thing to a customer's bare server:

  ```bash
  cd ~/code/fde-starter
  docker run --rm -v "$PWD":/kit -w /kit ubuntu:24.04 bash scripts/preflight.sh preflight.checks
  docker run --rm -v "$PWD":/kit -w /kit alpine sh scripts/preflight.sh preflight.checks
  ```

  The Ubuntu image has Bash but not Docker, uv or curl, so expect several FAIL lines, a WARN for the url check, and exit status 1. That's the preflight doing its job. The Alpine image has no Bash at all (B8), and its BusyBox `sh` lacks features the script uses, such as arrays, so the second command stops with an error.  
  **Done when:** you've read every line of the Ubuntu output and it tells a customer's engineer exactly what to install, and you've written in the kit's README what the Alpine result means and what to do about it (install Bash first, or document that the script needs it).

- [ ] **7. Write the README section** (short)  
  In the kit's README, add a "Preflight" section: what it checks, how to run it, what each exit status means, that it never prints a secret's value, and how to add a check.  
  **Done when:** a teammate could run it from the README alone.

### Practice engagement

- [ ] **8. Send Priya the preflight** (short)  
  Write a short note to Priya Raman at Kestrel Valley Health, the director of information security: what the script checks before the pilot install, that it changes nothing and prints no secret values, which endpoints it contacts, and that her team can read it first. Attach your `preflight.checks`. Then role-play her reply with Claude, using the [role-play prompt](../../discovery/mock-customer/README.md#role-play-with-claude) with Priya's name, and tell Claude you're sending this note ahead of the architecture review.  
  **Done when:** the note and what she pushed back on are in `~/fde-notes/kestrel/`.

## Self-check

1. Why does the preflight read and validate the whole checks file before running any check?

    <details><summary>Answer</summary>

    So a typo in line 9 fails fast with a clear usage error (exit 2) and a line number, instead of printing eight results and then stopping. It also keeps "your checks file is wrong" separate from "the machine isn't ready", which are different exit statuses for different people to fix.

    </details>

2. `tool git 2.9` fails on a machine with git 2.43 in one teammate's version of the script. What's the likely bug?

    <details><summary>Answer</summary>

    The versions are compared as strings, or as decimals, instead of part by part as whole numbers. As strings, "2.43" sorts before "2.9". Split on dots and compare each part numerically, treating a missing part as 0.

    </details>

3. Why is "can't read a version" a WARN and not a FAIL?

    <details><summary>Answer</summary>

    The tool is installed; only the script's parsing failed, perhaps because the tool prints its version differently. Failing would block a customer over the script's own limitation. A warning tells a human to look, without stopping the install.

    </details>

4. The preflight is about 180 lines of Bash, and Google's guide says to rewrite at 100. Defend or reject keeping it in Bash.

    <details><summary>Answer</summary>

    Defend: it must run on a bare machine before anything is installed, possibly before Python is there, and it mostly calls other tools, which is what the guide says shell is for. Its logic is a flat list of independent checks, with tests. Reject if it starts transforming data, calling APIs with real payloads or needing more structure; then the install should start with Python and run the checks there.

    </details>

5. Review of B7 and B8: the preflight's url check runs `curl` with `--max-time 5`. What goes wrong without it, and why not use `timeout 5 curl` instead?

    <details><summary>Answer</summary>

    A firewall that silently drops packets can leave `curl` waiting for minutes, so the preflight hangs instead of reporting a failure. `timeout` is GNU coreutils and isn't on macOS by default; `curl`'s own `--max-time` works everywhere `curl` does.

    </details>

## After the track

- Redo any exercise from scratch a few weeks later, without looking at your first answer. The gap is what makes it stick ([spaced review](../how-this-course-teaches.md#2-spaced-review)).
- Read [BashPitfalls](https://mywiki.wooledge.org/BashPitfalls) top to bottom once; you'll recognize most of them now.
- Use the [template](../../toolkit-bash/templates/script.sh) for every new script, and run ShellCheck on every script you touch at a customer.

## Sources

- [Google Shell Style Guide: when to use shell](https://google.github.io/styleguide/shellguide.html)
- [Kestrel Valley Health personas](../../discovery/mock-customer/personas.md)
- [ShellCheck](https://www.shellcheck.net/)
