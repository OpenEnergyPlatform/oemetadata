# SPDX-FileCopyrightText: 2026 Ludwig Hülk <@Ludee> © Reiner Lemoine Institut
# SPDX-FileCopyrightText: oemetadata <https://github.com/OpenEnergyPlatform/oemetadata/>
# SPDX-License-Identifier: MIT

"""Build the JSON-LD documents for the example graphs.

Shared by build_source/scripts/create_graph.py and the tests, so both
create exactly the same document.

The document is the example with the local context.json instead of the
remote context referenced in the example. Nothing else is added: the
example graphs show exactly what any JSON-LD processor produces from the
context and the metadata. Nodes without an identity in the data remain
blank nodes.
"""


def combine(example: dict, context: dict) -> dict:
    """Replace the remote @context of the example with the local context."""
    return {
        "@context": context["@context"],
        **{key: value for key, value in example.items() if key != "@context"},
    }


def build(example: dict, context: dict) -> dict:
    """Create the JSON-LD document for an example."""
    return combine(example, context)
