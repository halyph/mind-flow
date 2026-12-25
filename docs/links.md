---
hide:
  - navigation
  - toc
---

# Links

<iframe class="links" title="Links: what I have read and watched"></iframe>

<script>
  // Shows the list in the blog's light or dark mode, also after a switch.
  (() => {
    const frame = document.querySelector("iframe.links");
    const address = () =>
      "https://links.halyph.workers.dev/#" + (document.body.dataset.mdColorScheme === "slate" ? "dark" : "light");
    frame.src = address();
    new MutationObserver(() => frame.contentWindow.location.replace(address()))
      .observe(document.body, { attributeFilter: ["data-md-color-scheme"] });
  })();
</script>
