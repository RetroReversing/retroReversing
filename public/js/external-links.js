(function () {
  'use strict';

  var internalOrigins = new Set([window.location.origin]);
  var siteUrl = document.currentScript.getAttribute('data-site-url');
  if (siteUrl) internalOrigins.add(new URL(siteUrl, window.location.href).origin);

  function updateLink(link) {
    var url;
    try {
      url = new URL(link.getAttribute('href'), document.baseURI);
    } catch (error) {
      return;
    }
    if (!/^https?:$/.test(url.protocol) || internalOrigins.has(url.origin)) return;

    link.target = '_blank';
    link.relList.add('noopener', 'noreferrer');
  }

  function updateLinks(root) {
    if (root.nodeType !== 1 && root.nodeType !== 9) return;
    if (root.matches && root.matches('a[href]')) updateLink(root);
    root.querySelectorAll('a[href]').forEach(updateLink);
  }

  updateLinks(document);

  new MutationObserver(function (mutations) {
    mutations.forEach(function (mutation) {
      if (mutation.type === 'attributes') updateLink(mutation.target);
      else mutation.addedNodes.forEach(updateLinks);
    });
  }).observe(document.documentElement, {
    childList: true,
    subtree: true,
    attributes: true,
    attributeFilter: ['href']
  });
})();
