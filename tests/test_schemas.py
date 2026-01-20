from argument_mapping.schemas import ArgumentNode

def test_node_creation():
    node = ArgumentNode(
        id="N1",
        text="Test claim",
        type="claim",
        speaker="Regulator"
    )
    assert node.type == "claim"
