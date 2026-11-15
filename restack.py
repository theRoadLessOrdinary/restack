#!/usr/bin/env python3
"""Re-stack the selected objects in the order they were selected.

The first selected object stays where it is. Every other selected object is
moved directly above it, in selection order. Objects that come from a
different group or layer get a corrected transform, so they keep their
size and position on the canvas.

Standalone version of Ink/Stitch's "Re-stack objects in order of
selection" with the fix from inkstitch/inkstitch#4542.
"""

import inkex


class Restack(inkex.EffectExtension):

    def effect(self):
        objects = list(self.svg.selection)
        if len(objects) < 2:
            inkex.errormsg("Please select at least two objects to re-stack.")
            return

        first = objects[0]
        insert_parent = first.getparent()
        moved = objects[1:]

        # Save each moving object's full transform before it is detached,
        # but only for objects that are changing parent.
        old_transforms = [
            node.composed_transform() if node.getparent() is not insert_parent else None
            for node in moved
        ]

        # Remove the moving objects first so the insert position is right.
        for node in moved:
            node.getparent().remove(node)

        insert_pos = insert_parent.index(first) + 1
        insert_parent[insert_pos:insert_pos] = moved

        parent_transform = insert_parent.composed_transform()
        for node, old_transform in zip(moved, old_transforms):
            if old_transform is None:
                continue
            node.transform = (-parent_transform) @ old_transform


if __name__ == '__main__':
    Restack().run()
