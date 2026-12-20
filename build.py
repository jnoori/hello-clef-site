#!/usr/bin/env python3
"""Writes the two pages. The address for questions comes from the environment:
    CONTACT_EMAIL=... python3 build.py
Without it the pages only name the publisher.
"""
import html
import os
from pathlib import Path

HERE = Path(__file__).parent
PUBLISHER = 'Javad Noori'
address = html.escape(os.environ.get('CONTACT_EMAIL', '').strip())
link = f'<a href="mailto:{address}">{address}</a>' if address else ''
write = f' Write to {link}.' if link else ''
contact = f'{PUBLISHER}, {link}' if link else PUBLISHER


def page(title, base, body):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" href="{base}logo.png">
<link rel="stylesheet" href="{base}style.css">
</head>
<body>
<header><div class="in"><img src="{base}logo.png" alt=""><h1>{title}</h1></div></header>
<main>
{body}
</main>
</body>
</html>
'''


SUPPORT = f'''<p>Hello Clef is an app for learning to read music notes at first sight.</p>
<h2>Support</h2>
<p>Questions, ideas or a problem with the app?{write} It helps to name your device and what you did just before.</p>
<h2>No sound?</h2>
<p>Hello Clef stays quiet while an iPhone or iPad is in silent mode. Turn silent mode off, turn the volume up, and check that Note Sound is on in the app’s Settings.</p>
<h2>Privacy</h2>
<p>The app collects no data. Read the <a href="privacy/">privacy policy</a>.</p>'''

PRIVACY = f'''<p class="muted">Last updated December 19, 2026</p>
<p>Hello Clef is an app for learning to read music notes, published by {PUBLISHER}. The app collects no data about you.</p>
<h2>What stays on your device</h2>
<p>Your answers, your progress and your settings are stored only on your device. The app uses them to choose your questions and to show your progress.</p>
<h2>What the app does not do</h2>
<p>It has no account, no ads, no analytics and no tracking. It does not connect to the internet, does not ask for access to your camera, microphone, contacts or location, and shares nothing with us or anyone else.</p>
<h2>Children</h2>
<p>The app may be used by children. It collects no data from them either, and there is nothing to buy, no chat and no links to other websites in it.</p>
<h2>Backups</h2>
<p>If you back up your device, Apple or Google may keep a copy of the app’s data in your own backup, under their privacy policies. We cannot see it.</p>
<h2>Deleting your data</h2>
<p>Delete the app, and its data on that device is deleted with it. Copies in a backup can be removed in the settings of your device or account.</p>
<h2>If you write to us</h2>
<p>We see your address and your message, and use them only to answer you.</p>
<h2>Changes</h2>
<p>If a later version handles data differently, this policy will change before that version is released, with a new date at the top.</p>
<h2>Contact</h2>
<p>{contact}</p>
<p><a href="../">Support</a></p>'''

(HERE / 'index.html').write_text(page('Hello Clef', '', SUPPORT))
(HERE / 'privacy/index.html').write_text(
    page('Privacy policy of Hello Clef', '../', PRIVACY))
