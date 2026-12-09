import unittest

import dns.rdataclass
import dns.rdatatype
import dns.tokenizer
from dns.name import from_wire, PointerChainTooLong
from dns.rdtypes.IN.WKS import WKS


class TestDnspythonSecurityBackports(unittest.TestCase):

    def make_pointer_chain(self, count):
        message = bytearray(2 * (count + 1))

        for position in range(2, 2 * (count + 1), 2):
            target = position - 2
            message[position] = 0xC0 | (target >> 8)
            message[position + 1] = target & 0xFF

        return bytes(message)

    def test_accepts_16_compression_pointers(self):
        message = self.make_pointer_chain(16)
        name, _ = from_wire(message, 32)
        self.assertEqual(name.to_text(), ".")

    def test_rejects_17_compression_pointers(self):
        message = self.make_pointer_chain(17)
        with self.assertRaises(PointerChainTooLong):
            from_wire(message, 34)

    def test_rejects_wks_bitmap_larger_than_8192_bytes(self):
        with self.assertRaises(ValueError):
            WKS(
                dns.rdataclass.IN,
                dns.rdatatype.WKS,
                "192.0.2.1",
                6,
                b"\x00" * 8193,
            )

    def test_rejects_wks_service_number_above_65535(self):
        tokenizer = dns.tokenizer.Tokenizer("192.0.2.1 6 65536")
        with self.assertRaises(ValueError):
            WKS.from_text(
                dns.rdataclass.IN,
                dns.rdatatype.WKS,
                tokenizer,
            )


if __name__ == "__main__":
    unittest.main()
