# Logo and title

## Files

In `docs/assets/images/`:

| File | Use |
| --- | --- |
| `logo.svg` | Big logo: README, blog page |
| `logo-small.svg` | Header |
| `favicon.ico` | Browser tab, made from `logo-small.svg` |
| `wordmark.svg` | Only the title "mindFLOW", any colour |
| `logo.png` | Old logo, used by the RSS feed |

## Lettering

| Word | Font | Notes |
| --- | --- | --- |
| mind | [Comfortaa](https://fonts.google.com/specimen/Comfortaa), Bold 700 | Lowercase. Free, SIL Open Font License 1.1 |
| FLOW | No font, hand-drawn shapes | Capitals only. Traced from the original logo |

The font of the original FLOW is unknown. No Google font matches it.
The closest free one is [Kaushan Script](https://fonts.google.com/specimen/Kaushan+Script).

So use `wordmark.svg` for the title. It needs no web font.

## Colours

| Colour | Hex |
| --- | --- |
| Yellow | `#fae231` |
| Blue | `#00a1ff` |
| Black | `#000000` |
| White | `#ffffff` |

## Show the title on the site

The SVG works as a mask, so the title takes the text colour in light and dark mode.

### Anywhere on a page

```css
.wordmark {
  display: inline-block;
  height: 1.2em;
  aspect-ratio: 135 / 24;
  background: currentColor;
  -webkit-mask: url("../images/wordmark.svg") center / contain no-repeat;
  mask: url("../images/wordmark.svg") center / contain no-repeat;
}
```

```html
<span class="wordmark" role="img" aria-label="mindFLOW"></span>
```

### In the header

`docs/assets/css/extra.css` does the same for the site name: it hides the plain text and
draws `wordmark.svg`. Change `height: 1.2rem` there to resize the title.
