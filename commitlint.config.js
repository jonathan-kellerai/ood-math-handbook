// Conventional Commits enforcement for ood-math-handbook.
module.exports = {
  extends: ['@commitlint/config-conventional'],
  rules: {
    'type-enum': [
      2,
      'always',
      ['feat', 'fix', 'docs', 'refactor', 'chore', 'revert', 'test', 'build', 'perf', 'ci'],
    ],
    'subject-max-length': [2, 'always', 72],
    'subject-full-stop': [2, 'never', '.'],
    'body-max-line-length': [0, 'always', 100],
  },
};
