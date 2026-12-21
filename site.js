{
// 갤러리: 버튼과 방향키로 넘기기
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('.gal').forEach(g => {
  const row = g.querySelector('.row');
  const go = d => row.scrollBy({left: d * row.clientWidth * .8, behavior: still ? 'auto' : 'smooth'});
  g.querySelectorAll('button[data-d]').forEach(b => b.addEventListener('click', () => go(+b.dataset.d)));
  row.tabIndex = 0;
  row.addEventListener('keydown', e => {
    if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); }
  });
});

// 이미지 크게 보기
const dlg = document.getElementById('zoom');
if (dlg) {
  const zi = dlg.querySelector('img'), zp = dlg.querySelector('p');
  document.querySelectorAll('.gal img,.fig img').forEach(im => im.addEventListener('click', () => {
    zi.src = im.src; zi.alt = im.alt;
    zp.textContent = im.closest('figure')?.querySelector('figcaption')?.textContent || '';
    try { dlg.showModal(); } catch (e) {}
  }));
  dlg.querySelector('.x').addEventListener('click', () => dlg.close());
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
}
}
{
// 상단 바 앞뒤 버튼
document.querySelectorAll('.bar button[data-h]').forEach(b => b.addEventListener('click', () => history.go(+b.dataset.h)));
// 오른쪽 목차: 보고 있는 섹션 표시
const links = [...document.querySelectorAll('.toc a[href^="#"]:not(.up)')];
if (links.length) {
  const secs = links.map(a => document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);
  const mark = () => {
    let cur = secs[0];
    for (const s of secs) if (s.getBoundingClientRect().top < 140) cur = s;
    links.forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + cur.id));
  };
  addEventListener('scroll', mark, {passive: true}); mark();
}
}
