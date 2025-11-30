from setuptools import setup

setup(
    name="hls-download",
    py_modules=["hls_download"],
    install_requires=["click"],
    entry_points={
        "console_scripts": [
            "hls-download = hls_download:main",
        ],
    },
)