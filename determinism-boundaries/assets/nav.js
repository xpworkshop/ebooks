/* Sidebar active-link highlighter. 纯前端，无依赖。*/
(function () {
  const path = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.sidebar a').forEach((a) => {
    const href = (a.getAttribute('href') || '').split('/').pop();
    if (href === path) a.classList.add('active');
  });
})();
