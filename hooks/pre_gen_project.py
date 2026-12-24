"""
Check the answers before the project is generated.

The names follow the rules Smarter applies to the resources that the project's manifests will declare, so that the
conventions the generated repository documents are ones Smarter accepts.

Cookiecutter renders this file with the answers (as JSON strings, which are Python string literals
too, whatever they contain), then runs it. A non-zero exit stops generation.
"""

import re
import sys

SLUG = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$")
"""A slug: lowercase words separated by single hyphens, as file and folder names use them."""
SNAKE_CASE = re.compile(r"^[a-z0-9]+(?:_[a-z0-9]+)*$")
"""A resource's name, as ``SmarterValidator.VALID_SNAKE_CASE`` accepts it: lowercase words separated by underscores."""
DOMAIN = re.compile(r"^[a-z0-9]([a-z0-9-]*[a-z0-9])?(\.[a-z0-9]([a-z0-9-]*[a-z0-9])?)+$")
"""A domain name, lowercase, with at least one dot, which starts an annotation's key."""
GITHUB_OWNER = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]{0,38}$")
"""A GitHub user or organization name."""
PREFIX_LENGTH = 30
"""The longest resource prefix: it leaves room in a resource's name for what the resource is."""

ANSWERS = {
    "project_name": {{ cookiecutter.project_name | tojson }},
    "project_slug": {{ cookiecutter.project_slug | tojson }},
    "repository_name": {{ cookiecutter.repository_name | tojson }},
    "resource_prefix": {{ cookiecutter.resource_prefix | tojson }},
    "organization_name": {{ cookiecutter.organization_name | tojson }},
    "project_description": {{ cookiecutter.project_description | tojson }},
    "backoffice_departments": {{ cookiecutter.backoffice_departments | tojson }},
    "annotation_domain": {{ cookiecutter.annotation_domain | tojson }},
    "github_owner": {{ cookiecutter.github_owner | tojson }},
}
"""The answers, by question name."""

FREE_TEXT = ("project_name", "organization_name", "project_description")
"""The answers written into Markdown and YAML comments, where a line break would end them early."""


def departments(answer: str) -> list[str]:
    """
    Split the answer to ``backoffice_departments`` into department folder names.

    :param answer: The departments, separated by commas, e.g. ``it, hr``. May be empty.
    :returns: The names, stripped of spaces, without empty ones, e.g. ``["it", "hr"]``.
    """
    return [name.strip() for name in answer.split(",") if name.strip()]


def problems(answers: dict[str, str]) -> list[str]:
    """
    Check the answers.

    :param answers: The answers, by question name, as strings.
    :returns: A description of each answer that is refused, naming the question and how to fix it. Empty when every
        answer is acceptable.
    """
    found = []
    for field in ("project_slug", "repository_name"):
        if not SLUG.match(answers[field]):
            found.append(f"{field} {answers[field]!r}: use lowercase letters and digits, in words separated by hyphens")
    prefix = answers["resource_prefix"]
    if not SNAKE_CASE.match(prefix):
        found.append(f"resource_prefix {prefix!r}: use lowercase letters and digits, in words separated by underscores")
    elif len(prefix) > PREFIX_LENGTH:
        found.append(f"resource_prefix {prefix!r}: use at most {PREFIX_LENGTH} characters")
    names = departments(answers["backoffice_departments"])
    for name in names:
        if not SLUG.match(name):
            found.append(
                f"backoffice_departments {name!r}: name each department with lowercase letters and digits, "
                "in words separated by hyphens"
            )
    if len(set(names)) != len(names):
        found.append("backoffice_departments names a department twice")
    if not DOMAIN.match(answers["annotation_domain"]):
        found.append(f"annotation_domain {answers['annotation_domain']!r} is not a lowercase domain name")
    if not GITHUB_OWNER.match(answers["github_owner"]):
        found.append(f"github_owner {answers['github_owner']!r} is not a GitHub user or organization name")
    for field in FREE_TEXT:
        if not answers[field].strip():
            found.append(f"{field} is empty")
        elif "\n" in answers[field]:
            found.append(f"{field} may not contain line breaks")
    return found


def main() -> int:
    """
    Check the answers, and print each problem on standard error.

    :returns: The exit status: 1 if an answer is refused, which stops generation, otherwise 0.
    """
    found = problems(ANSWERS)
    for problem in found:
        print(f"error: {problem}", file=sys.stderr)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
