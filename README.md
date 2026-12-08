# Re-stack in Order of Selection

**Made for [Ink/Stitch](https://inkstitch.org) machine embroidery.**

An Inkscape extension that changes the stacking order (z-order) of objects to match the order you clicked them.

The first object you select stays where it is. Every other selected object moves directly above it, in the order you selected them. Objects that come from a different group or layer keep their size and position on the canvas.

![Re-stack demo](docs/demo.gif)

## Using it

1. Click the object that should stay put.
2. Shift+click the other objects, in the order you want them stacked above it.
3. Pick **Extensions > Map's Edge Tools > General > Layers > Re-stack in Order of Selection**.

It runs at once, with no dialog, as one undo step. It needs at least 2 selected objects.

## Why

Ink/Stitch has a "Re-stack objects in order of selection" tool. This is a standalone version of it that fixes [Ink/Stitch issue #4542](https://github.com/inkstitch/inkstitch/issues/4542), "Re-stack objects doesn't handle transforms": objects moved out of another group or layer no longer jump to a new spot. It doesn't need Ink/Stitch installed.

## Install

1. Copy this folder into Inkscape's user extensions folder. To find it, open **Edit > Preferences > System** and look at **User extensions**.
2. Restart Inkscape.

## Requirements

Inkscape 1.x. Built and tested on Inkscape 1.4 on Linux.
