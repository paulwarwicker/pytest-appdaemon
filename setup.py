import ast
from pathlib import Path
from setuptools import setup, find_packages

def get_version():
    init_file = Path(__file__).parent / "pytest_appdaemon" / "__init__.py"
    tree = ast.parse(init_file.read_text(encoding="utf-8"))

    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "__version__":
                    return ast.literal_eval(node.value)

    raise RuntimeError("Unable to determine pytest-appdaemon version")

with open("README.md", encoding="utf-8") as f:
    readme = f.read()

tests_require = ["pytest"]

setup(
    name="pytest-appdaemon",
    version=get_version(),
    description="Utilities for testing AppDaemon applications",
    long_description=readme,
    long_description_content_type="text/markdown",
    author="Paul Warwicker",  # Acknowledging the original work of Nick Whyte
    author_email="paul.warwicker@gmail.com",
    url="https://github.com/paulwarwicker/pytest-appdaemon",
    entry_points={
        "pytest11": [
            "pytest_appdaemon = pytest_appdaemon.pytest_plugin"
        ]
    },
    install_requires=[
        "appdaemon",
        "pytest",
        "pytest-asyncio",
    ],
    setup_requires=["pytest-runner"],
    extras_require={"pytest": ["pytest"]},
    license="MIT",
    classifiers=["Framework :: Pytest"],
    packages=find_packages(exclude=("pytest_appdaemon_tests",)),
)   
