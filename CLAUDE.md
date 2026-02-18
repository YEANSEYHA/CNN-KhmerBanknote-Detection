# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a data collection and preprocessing project for Khmer (Cambodian) banknote image classification. The project is in its early stages — currently only raw image data exists with no source code or build configuration.

## Directory Structure

- **data_preprocessing/khmer bank note/** — Raw JPG photos of Khmer banknotes (24 images, ~102 MB total)
- **dataset/** — Reserved for processed/organized output data (currently empty)

## Current State

No build system, package manager, test framework, or scripts are configured yet. The project needs:
- A Python environment with dependencies (e.g., `requirements.txt` or `pyproject.toml`)
- Image preprocessing scripts (likely using OpenCV, PIL/Pillow)
- A machine learning pipeline (TensorFlow, PyTorch, or similar) for banknote classification
- Data organization by denomination into `dataset/` subdirectories
