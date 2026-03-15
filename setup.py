from setuptools import setup, find_packages

setup(
    name="razorpay-cli",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "razorpay>=1.4.0",
        "click>=8.0.0",
    ],
    entry_points={
        "console_scripts": [
            "razorpay-cli=razorpay_cli.main:cli",
        ],
    },
    python_requires=">=3.8",
)
