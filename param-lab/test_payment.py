from unittest.mark import Mock
from payment import Orderprocessor

def test_order_processor():
    fake_gateway = Mock()
    fake_gateway.charge.return_value = "SUCCESS-12345"

    processor = Orderprocessor(fake_gateway)
    result = processor.process(100)

    assert result == "Order processed: SUCCESS-12345"