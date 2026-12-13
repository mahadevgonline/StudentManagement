# Contributing to StudentManagement

This guide demonstrates how to contribute to `StudentManagement` using GitHub **Forking** and **Pull Requests (PRs)**.

## 1. Fork the Repository (External Contributors)

> Note: GitHub does not allow forking your own personal repository into the same personal account. Forking is used by external contributors or when forking into an organization.

1. Visit `https://github.com/mahadevgonline/StudentManagement` and click **Fork**.
2. Clone your fork locally:
   ```bash
   git clone https://github.com/<your-username>/StudentManagement.git
   cd StudentManagement
   ```
3. Add the original repository as `upstream`:
   ```bash
   git remote add upstream https://github.com/mahadevgonline/StudentManagement.git
   ```

## 2. Create a Feature Branch & Commit

1. Sync `main` and create a feature branch:
   ```bash
   git checkout main
   git pull upstream main
   git checkout -b feat/your-feature
   ```
2. Make changes, run tests (`python -m unittest discover -s tests -v`), and commit using [Conventional Commits](https://www.conventionalcommits.org/):
   ```bash
   git add <files>
   git commit -m "feat: describe your change"
   ```

## 3. Push and Open a Pull Request

1. Push your branch:
   ```bash
   git push -u origin feat/your-feature
   ```
2. On GitHub, click **Compare & pull request**, select `mahadevgonline/StudentManagement` (`main`) as the base branch, add a clear summary, and submit the Pull Request.
