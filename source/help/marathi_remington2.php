<?php
  $pagename = 'Marathi Remington 2 Keyboard Help';
  $pagetitle = $pagename;
  require_once('header.php');
?>

<p>This keyboard types Marathi in Unicode with the Remington 2 typewriter layout.</p>

<h2>Typing rules</h2>
<ul>
  <li>Type ि before its letter: <b>f d</b> gives कि. Nothing shows until the letter is typed.</li>
  <li>Type र् (reph) after the letter and its vowel sign: <b>d Shift+Z</b> gives र्क.</li>
  <li>Backslash joins two letters: <b>d \ r</b> gives क्त.</li>
  <li>For ऱ्या use Shift with backslash: <b>j Shift+\ ; k</b>.</li>
  <li>Press backslash twice, then a key, for the third layer: <b>\ \ o</b> gives ॐ.</li>
  <li>Press backslash three times, then a key, for special characters: <b>\ \ \ Shift+4</b> gives ₹.</li>
</ul>

<h2>Keyboard layout</h2>
<div id='osk' data-states='default shift rightalt rightalt-shift'></div>
