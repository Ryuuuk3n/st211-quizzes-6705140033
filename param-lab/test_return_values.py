from unittest.mock import Mock

def test_multiple_return_values():
    mock = Mock()
    mock.get_status.side_effect = [1, 2, 3]

    assert mock.get_status() == 1
    assert mock.get_status() == 2 
    assert mock.get_status() == 3
