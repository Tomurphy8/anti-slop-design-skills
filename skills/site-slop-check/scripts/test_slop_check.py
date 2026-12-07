"""python3 test_slop_check.py"""
import unittest

import slop_check as S
from slop_check import scan

BAD = """<html><head><title>Acme</title><style>.eyebrow{text-transform:uppercase}.stats .label{text-transform:uppercase}
.stats .card .label{text-transform:none}</style></head><body><nav><a>LONG MENU LABEL</a></nav><main>
<span class="eyebrow">Payments infrastructure</span><h1 class="bg-clip-text">The future of money</h1>
<p>It's not just a wallet, it's a movement.</p><div class="eyebrow">How it works</div><h2>Payments are easy. Payouts are hard.</h2>
<p>A seamless, robust way to pay. We believe in transparent money.</p>
<section class="stats"><div class="card"><div class="label">Chains supported</div></div></section><a>Learn more</a></main></body></html>"""
GOOD = """<html><body><main><h1>Pay 40 suppliers from one screen</h1><p>Upload the invoices. Acme pays them on the due date.</p>
<p>Fees are 0.4% with no hidden charge under $10,000.</p><h2>What it costs</h2><a>Book a 20-minute demo</a></main></body></html>"""


class T(unittest.TestCase):
    def keys(self, src):
        return {f["key"]: f for f in scan(src)["findings"]}

    def test_bad_page(self):
        k = self.keys(BAD)
        self.assertEqual(set(k), {"caps_labels", "badge", "gradient", "pair_headline", "negation", "vocabulary", "meta_copy", "vague_cta"})
        self.assertEqual(k["pair_headline"]["quotes"], ["Payments are easy. Payouts are hard."])

    def test_a_later_css_rule_switches_capitals_off(self):
        self.assertNotIn("CHAINS SUPPORTED", self.keys(BAD)["caps_labels"]["quotes"])

    def test_a_rule_limited_to_another_component_does_not_count(self):
        css = "<style>.label[data-v-1]{text-transform:uppercase}</style><h1>Pay suppliers</h1>"
        row = "<div class='label' data-v-%d>%s</div>"
        self.assertEqual(self.keys(css + row % (2, "Chains supported") + row % (2, "Events indexed")), {})
        self.assertIn("caps_labels", self.keys(css + row % (1, "Chains supported") + row % (1, "Events indexed")))

    def test_menu_is_ignored(self):
        self.assertNotIn("LONG MENU LABEL", self.keys(BAD)["caps_labels"]["quotes"])

    def test_plain_page_is_clean(self):
        self.assertEqual(self.keys(GOOD), {})

    def test_hidden_text_and_scripts_are_ignored(self):
        self.assertEqual(self.keys("<main><h1>Pay suppliers</h1><p aria-hidden='true'>seamless robust</p><script>'unlock elevate'</script></main>"), {})

    def test_broken_html_does_not_crash(self):
        scan("<div><p>one<h1>two</div></section><b>three")
        scan("")

    def test_control_characters_are_removed(self):
        r = S.scan("<h1>Fast.\x1b[31m Safe.\u202e Cheap.</h1>")
        self.assertNotIn("\x1b", r["h1"] + r["findings"][0]["quotes"][0])
        self.assertNotIn("\u202e", r["h1"])
        self.assertEqual(S.plain("Pay\U000e0041\U000e0042 now\u00ad\ufe0f"), "Pay now")       # tag characters hide text from people
        self.assertEqual(S.plain("one\u2028two\u2029three\r\nfour"), "one two three four")

    def test_stylesheet_redirect_to_another_host_is_refused(self):
        import http.server
        import threading

        class H(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(302)
                self.send_header("Location", "http://localhost:1/inside.css")
                self.end_headers()

            def log_message(self, *a):
                pass
        srv = http.server.HTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=srv.handle_request, daemon=True).start()
        host = f"127.0.0.1:{srv.server_port}"
        with self.assertRaises(ValueError):
            S.get(f"http://{host}/a.css", host=host)
        srv.server_close()


if __name__ == "__main__":
    unittest.main()
