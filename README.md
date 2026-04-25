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
- Copy your image into the `input` folder.
- Run the python script with `uv run main.py`
- You will find the converted images in the `output` folder