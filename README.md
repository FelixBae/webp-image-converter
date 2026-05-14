# Image Converter

A tiny Python script that converts `.webp` images into `.jpg` files. Because sometimes PowerPoint just refuses to cooperate, and you don’t have time to negotiate with it.

**The Problem**

You’re building a presentation. It’s going well. You find the perfect image. You download it. You drag it into PowerPoint.

Nope.

PowerPoint stares back at you, unimpressed. `.webp`? Never heard of it. 

**The Solution**

Run this python script.

It takes your `.webp` images and turns them into `.jpg` files PowerPoint actually understands.



## Prerequisits
- Make sure you have the package manager `uv` (astral) installed


## Setup
- Clone this project
- Then run `uv sync` in the project folder

## Usage
- Run the python script with `uv run main.py`


## LICENSING

This project uses the following open-source libraries:

- **PySide6 (Qt for Python)**
  Licensed under the GNU Lesser General Public License v3 (LGPLv3).
  Full license text: https://www.gnu.org/licenses/lgpl-3.0.html

- **Pillow (PIL Fork)**
  Licensed under the Historical Permission Notice and Disclaimer (HPND), also known as the PIL Software License.
  Full license text: https://github.com/python-pillow/Pillow/blob/main/LICENSE

---
For the full license texts, please refer to the links above or the respective library repositories.