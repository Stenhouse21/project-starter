# Contributing

Thanks for taking the time to help improve this project. This guide explains the simplest way to contribute.

## Reporting a bug

1. Search the existing issues to check it has not already been reported.
2. Open a new issue using the *Bug report* template.
3. Include what you expected, what happened instead, and the steps to reproduce it.

## Suggesting a feature

Open an issue using the *Feature request* template and describe the problem you want solved, not only the solution you have in mind.

## Submitting a pull request

1. Fork the repository and create a branch from `main`, for example `fix/typo-in-readme`.
2. Keep changes focused on one thing and follow the existing code style.
3. Add or update tests when behaviour changes, and run the test suite locally:

   ```bash
   python3 -m unittest discover -s tests -v
   ```

4. Write commit messages in the imperative mood, for example `Add install instructions to README`.
5. Open the pull request and describe what changed and why. Link the issue it closes, if there is one.

A maintainer will review as soon as they can. Please be patient and open to feedback.

## Code of conduct

By participating you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
