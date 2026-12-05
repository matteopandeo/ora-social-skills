import importlib.util
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageChops, ImageColor


renderer_path = Path(__file__).resolve().parents[1] / "scripts" / "render.py"
spec = importlib.util.spec_from_file_location("ora_render", renderer_path)
renderer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(renderer)


class StatementTest(unittest.TestCase):
    def test_short_statement_uses_full_color_without_a_photo(self):
        image = renderer.render({
            "layout": "statement",
            "headline": "UNA SCUOLA DI QUALITÀ",
            "accent": "PER TUTTI",
        })
        self.assertEqual(image.size, (1080, 1440))
        self.assertEqual(image.mode, "RGB")
        background = ImageColor.getrgb("#161616")
        self.assertEqual(image.getpixel((0, 0)), background)
        title = image.crop((0, 300, 1080, 950))
        colors = {color for _, color in title.getcolors(maxcolors=title.width * title.height)}
        self.assertIn(ImageColor.getrgb(renderer.YELLOW), colors)

    def test_photo_statement_leaves_separate_areas_for_source_and_thesis(self):
        with tempfile.TemporaryDirectory() as directory:
            photo = Path(directory) / "photo.png"
            Image.new("RGB", (1080, 1440), "#E0E0E0").save(photo)
            image = renderer.render({
                "layout": "statement",
                "background": str(photo),
                "publisher": "NOTIZIARIO DI PROVA",
                "source_text": "«In arrivo nuove misure per le scuole del territorio»",
                "headline": "LA QUALITÀ DELLA SCUOLA",
                "accent": "VIENE PRIMA",
                "body": "Le risorse devono arrivare dove servono, con tempi chiari e obiettivi verificabili.",
                "highlight": ["tempi chiari", "obiettivi verificabili"],
            })
        self.assertEqual(image.size, (1080, 1440))
        self.assertLess(image.getpixel((0, 250))[0], image.getpixel((0, 420))[0])
        for top, bottom in [(50, 114), (184, 380), (470, 950), (1334, 1402)]:
            band = image.crop((0, top, 1080, bottom))
            edge = image.crop((0, top, 1, bottom)).resize(band.size)
            self.assertIsNotNone(ImageChops.difference(band, edge).getbbox())

    def test_long_statement_keeps_room_for_author_and_cta(self):
        image = renderer.render({
            "layout": "statement",
            "source_text": "Il rapporto annuale mette in evidenza i risultati delle scuole e "
                           "ricorda che la qualità dei servizi varia molto tra i territori.",
            "headline": "FAR CRESCERE LE COMPETENZE E GARANTIRE LE STESSE OPPORTUNITÀ",
            "accent": "IN TUTTI I TERRITORI",
            "body": "Investire nella formazione significa assicurare tempi certi, "
                    "misurare i risultati e mettere scuole e famiglie nelle condizioni di scegliere.",
            "name": "Nome di prova",
            "cta": "Leggi il documento",
        })
        background = ImageColor.getrgb("#161616")
        cta = image.crop((0, 1174, 1080, 1305))
        self.assertIsNotNone(ImageChops.difference(cta, Image.new("RGB", cta.size, background)).getbbox())
        gap = image.crop((0, 1310, 1080, 1330))
        self.assertEqual(gap.getextrema(), tuple((channel, channel) for channel in background))

    def test_rejects_text_that_does_not_fit(self):
        with self.assertRaisesRegex(ValueError, "tesi.*supera lo spazio"):
            renderer.render({"layout": "statement", "headline": "PAROLA " * 120})

    def test_rejects_ambiguous_or_unreadable_backgrounds(self):
        brief = {"layout": "statement", "headline": "Un titolo"}
        with self.assertRaisesRegex(ValueError, "foto oppure"):
            renderer.render({**brief, "background": "photo.png", "background_color": "#161616"})
        with self.assertRaisesRegex(ValueError, "contrasto"):
            renderer.render({**brief, "background_color": "#FFFFFF"})


if __name__ == "__main__":
    unittest.main()
