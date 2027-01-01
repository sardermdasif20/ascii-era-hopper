# ASCII Era Hopper

[![gallery](https://github.com/sardermdasif20/ascii-era-hopper/actions/workflows/gallery.yml/badge.svg)](https://github.com/sardermdasif20/ascii-era-hopper/actions/workflows/gallery.yml)

**[Watch the live gallery](https://sardermdasif20.github.io/ascii-era-hopper/)**

[![The gallery playing Barishal at Dawn](docs/gallery.jpg)](https://sardermdasif20.github.io/ascii-era-hopper/)

Twenty original animations made from ASCII letters, numbers, and symbols. Python draws each scene from procedural shapes and turns its light and color into a 112 × 50 character grid. The gallery plays the eight-second loops and lets you save a frame as PNG or download a plain-text still.

| Work | Setting | Python scene |
| --- | --- | --- |
| Clay Receipt | c. 1750 BCE | [Scene](works/clay_receipt.py) |
| The Sun Blinked | 585 BCE | [Scene](works/the_sun_blinked.py) |
| Vesuvian Sky | 79 CE | [Scene](works/vesuvian_sky.py) |
| Snail Court | c. 1300 | [Scene](works/snail_court.py) |
| The First Lift | 1783 | [Scene](works/the_first_lift.py) |
| Midnight Frequency | 1920s | [Scene](works/midnight_frequency.py) |
| Lunar Postcard | 1969 | [Scene](works/lunar_postcard.py) |
| Dial-up Aquarium | 1996 | [Scene](works/dial_up_aquarium.py) |
| Vending Oracle | Present day | [Scene](works/vending_oracle.py) |
| Buffering Possum | Present day | [Scene](works/buffering_possum.py) |

## 2026 memes

| Work | Meme inspiration | Python scene |
| --- | --- | --- |
| Reset to 2016 | [The Great Meme Reset of 2026](https://knowyourmeme.com/memes/the-great-meme-reset-of-2026) | [Scene](works/reset_to_2016.py) |
| Plush Passenger | [Punch the Monkey](https://knowyourmeme.com/memes/punch-the-monkey-ichikawa-city-zoo) | [Scene](works/plush_passenger.py) |
| Shape Return Desk | [The Shape Store](https://knowyourmeme.com/memes/the-shape-store-ai-video) | [Scene](works/shape_return_desk.py) |
| Aero Yam | [Frutiger Aero Yams](https://knowyourmeme.com/memes/frutiger-aero-yams) | [Scene](works/aero_yam.py) |
| Paw Request | [Snow Leopard Paws at You](https://knowyourmeme.com/memes/snow-leopard-paws-at-you) | [Scene](works/paw_request.py) |
| Jovian Voicemail | [Jupiter Incident 2011](https://knowyourmeme.com/memes/jupiter-incident-2011) | [Scene](works/jovian_voicemail.py) |
| Third Kind of Number | [Pleccative Numbers](https://knowyourmeme.com/memes/pleccative-numbers) | [Scene](works/third_kind_of_number.py) |

## Barishal, Meowl, and Aura Farming

| Work | Place or meme inspiration | Python scene |
| --- | --- | --- |
| Barishal at Dawn | [Kirtankhola River, Barishal, Bangladesh](https://en.banglapedia.org/index.php/Kirtankhola_River) | [Scene](works/barishal_dawn.py) |
| Meowl | [Meowl](https://knowyourmeme.com/memes/meowl) | [Scene](works/meowl.py) |
| Aura Farming | [Indonesian Boat Racing Kid](https://knowyourmeme.com/memes/indonesian-boat-racing-kid) | [Scene](works/aura_farming.py) |

## Open the gallery

The complete download includes the rendered media. Serve the gallery with Python and visit [localhost:3000](http://localhost:3000).

```sh
python -m http.server 3000 --directory web
```

Choose **2026** in the collection for the seven loops inspired by that year’s memes, or **Landscapes** for Barishal at Dawn. The left and right arrow keys move between works while the player has focus. Animations start paused when the browser requests reduced motion. You can play them using the Play button.

## Render a piece

Install Pillow. FFmpeg with libx264 is required for MP4 export. Use a truecolor terminal of at least 112 columns by 51 lines for terminal playback.

```sh
python -m pip install -r requirements.txt
python render.py the-sun-blinked --png eclipse.png --text eclipse.txt
python render.py lunar-postcard --video lunar-postcard.mp4
python render.py buffering-possum --terminal
```

Add `--at SECONDS` to choose a still within a loop. Run `python render.py --help` for the complete list of scene IDs and options. Press Ctrl+C to exit terminal playback.

The gallery’s Source download contains the Python renderers and catalog. The complete download also contains the gallery and all of its media.

## Rights and inspiration

The original code, gallery, copy, and artwork in ASCII Era Hopper are dedicated to the public domain under [CC0 1.0 Universal](LICENSE.txt), to the extent allowed by law. All artwork is generated locally by these renderers from original shapes and letters. The historical scenes are artistic interpretations and the meme scenes use original designs and captions.

ASCII Era Hopper takes inspiration from the animated character grids and per-work documentation in [JIN2’s ASCII Code Art archive](https://github.com/JIN2-ASCII/-JIN2-ASCII). No code, images, frame data, or other assets from that collection are included.
