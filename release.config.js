/**
 * semantic-release, run by .github/workflows/release.yml on each push to main.
 *
 * It reads the conventional commits since the last v* tag: a fix or perf releases a patch, a feat a
 * minor version, and a BREAKING CHANGE a major version. It adds the release's notes to
 * CHANGELOG.md and its version to cookiecutter.json, commits both, tags the commit v<version>, and creates the GitHub release. The tags
 * let people, and App Builder in Smarter's web console, generate from a known version of the template:
 *
 *   cookiecutter gh:smarter-sh/smarter-cookiecutter --checkout v1.1.0
 */
module.exports = {
  branches: ["main"],
  tagFormat: "v${version}",
  plugins: [
    [
      "@semantic-release/commit-analyzer",
      {
        preset: "conventionalcommits",
        releaseRules: [
          { type: "docs", release: false },
          { type: "test", release: false },
          { type: "style", release: false },
          { type: "refactor", release: false },
        ],
        parserOpts: {
          noteKeywords: ["BREAKING CHANGE", "BREAKING CHANGES"],
        },
      },
    ],
    [
      "@semantic-release/release-notes-generator",
      {
        preset: "conventionalcommits",
        presetConfig: {
          types: [
            { type: "feat", section: "Features", hidden: false },
            { type: "fix", section: "Bug Fixes", hidden: false },
            { type: "refactor", section: "Refactoring", hidden: false },
            { type: "perf", section: "Performance", hidden: false },
          ],
        },
      },
    ],
    ["@semantic-release/changelog", { changelogFile: "CHANGELOG.md", changelogTitle: "# Changelog" }],
    [
      // Write the release's version into cookiecutter.json, from which each generated repository gets
      // its .smarter-cookiecutter. The next plugin commits it, and the release's tag is on that commit.
      "@semantic-release/exec",
      { prepareCmd: 'sed -i \'s/"_version": "[^"]*"/"_version": "${nextRelease.version}"/\' cookiecutter.json' },
    ],
    [
      "@semantic-release/git",
      {
        assets: ["CHANGELOG.md", "cookiecutter.json"],
        message: "chore(release): ${nextRelease.version} [skip ci]\n\n${nextRelease.notes}",
      },
    ],
    ["@semantic-release/github", { successComment: false, failComment: false, releasedLabels: false }],
  ],
};
