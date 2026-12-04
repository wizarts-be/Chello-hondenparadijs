// Chello's Hondenparadijs: menu, stay switcher, booking form. Everything works without this file too.
(() => {
  // mobile menu
  const btn = document.querySelector('.nav__menu');
  const sheet = document.getElementById('sheet');
  if (btn && sheet) {
    const set = (open) => {
      sheet.hidden = !open;
      btn.setAttribute('aria-expanded', String(open));
      btn.textContent = open ? 'Sluiten' : 'Menu';
      document.body.style.overflow = open ? 'hidden' : '';
      if (open) sheet.querySelector('a')?.focus();
    };
    btn.addEventListener('click', () => set(sheet.hidden));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !sheet.hidden) { set(false); btn.focus(); } });
    matchMedia('(min-width: 68.0625rem)').addEventListener('change', (m) => { if (m.matches) set(false); });
  }

  // tabs (vakantie / dag)
  document.querySelectorAll('[data-tabs]').forEach((root) => {
    const tabs = [...root.querySelectorAll('[role="tab"]')];
    const show = (tab, focus) => {
      tabs.forEach((t) => {
        const on = t === tab;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) tab.focus();
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => show(t));
      t.addEventListener('keydown', (e) => {
        const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (d) { e.preventDefault(); show(tabs[(i + d + tabs.length) % tabs.length], true); }
      });
    });
    show(tabs.find((t) => t.getAttribute('aria-selected') === 'true') || tabs[0]);
  });

  // booking form: checks the fields; sends only once an endpoint is set
  document.querySelectorAll('form[data-endpoint]').forEach((form) => {
    const status = form.querySelector('.form__status');
    const help = (input, msg) => {
      const h = document.getElementById(input.getAttribute('aria-describedby'));
      input.setAttribute('aria-invalid', msg ? 'true' : 'false');
      if (h) { h.textContent = msg || ''; h.classList.toggle('err', !!msg); }
    };
    const check = (input) => {
      if (input.validity.valueMissing) return 'Vul dit nog in.';
      if (input.type === 'email' && input.validity.typeMismatch) return 'Schrijf je e-mailadres als naam@voorbeeld.be.';
      if (input.name === 'check_out' && form.check_in.value && input.value && input.value < form.check_in.value) return 'De check-out ligt voor de check-in. Kies een latere datum.';
      return '';
    };
    form.querySelectorAll('input[aria-describedby], textarea[aria-describedby]').forEach((i) => i.addEventListener('blur', () => { if (i.value) help(i, check(i)); }));
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      let first = null;
      form.querySelectorAll('input[aria-describedby], textarea[aria-describedby]').forEach((i) => { const m = check(i); help(i, m); if (m && !first) first = i; });
      status.classList.remove('err');
      if (first) { status.textContent = 'Er ontbreekt nog iets. Kijk de rood gemarkeerde velden na.'; status.classList.add('err'); first.focus(); return; }
      if (!form.dataset.endpoint) { status.textContent = 'Er is niets verstuurd: dit formulier is nog niet gekoppeld. Bel of mail ons intussen.'; return; }
      const submit = form.querySelector('[type="submit"]');
      submit.setAttribute('aria-busy', 'true'); submit.disabled = true;
      fetch(form.dataset.endpoint, { method: 'POST', body: new FormData(form) })
        .then((r) => { status.textContent = r.ok ? 'Je aanvraag is verstuurd. We laten zo snel mogelijk weten of je data vrij zijn.' : 'Dat lukte niet. Probeer het over een minuut opnieuw of bel ons.'; })
        .catch(() => { status.textContent = 'Dat lukte niet. Probeer het over een minuut opnieuw of bel ons.'; })
        .finally(() => { submit.removeAttribute('aria-busy'); submit.disabled = false; });
    });
  });
  // home hero: three dogs, the dots pick one; turns on its own unless motion is reduced
  document.querySelectorAll('[data-slides]').forEach((root) => {
    const dogs = [...root.querySelectorAll('.dao__dog')];
    const dots = [...root.querySelectorAll('.dao__dots button')];
    let i = 0, timer = null;
    const show = (n) => {
      i = (n + dogs.length) % dogs.length;
      dogs.forEach((d, k) => { d.classList.toggle('is-on', k === i); if (k === i) d.loading = 'eager'; });
      dots.forEach((b, k) => b.setAttribute('aria-pressed', String(k === i)));
    };
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const start = () => { if (!still) timer = setInterval(() => show(i + 1), 6000); };
    dots.forEach((b, k) => b.addEventListener('click', () => { clearInterval(timer); show(k); }));
    root.addEventListener('mouseenter', () => clearInterval(timer));
    root.addEventListener('focusin', () => clearInterval(timer));
    dogs.slice(1).forEach((d) => { d.loading = 'eager'; });
    start();
  });

  // home hero: soft parallax on cursor and scroll, plus a WebGL light on the honey field. Off with reduced motion.
  const hero = document.querySelector('.vold');
  if (hero && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const word = hero.querySelector('.vold__word');
    const dog = hero.querySelector('.vold__dog');
    const badge = hero.querySelector('.vold__badge-wrap');
    const fine = matchMedia('(pointer: fine)').matches;
    let tx = 0, ty = 0, mx = 0, my = 0, visible = true, raf = 0, t0 = performance.now();

    // read a token colour as rgb floats
    const tok = (name) => {
      const c = document.createElement('canvas').getContext('2d');
      c.fillStyle = getComputedStyle(document.documentElement).getPropertyValue(name).trim();
      c.fillRect(0, 0, 1, 1);
      const d = c.getImageData(0, 0, 1, 1).data;
      return [d[0] / 255, d[1] / 255, d[2] / 255];
    };

    // WebGL: honey field, a lighter glow that trails the cursor, slow drifting warmth, fine grain
    const cv = hero.querySelector('.vold__gl');
    const gl = cv && cv.getContext('webgl', { premultipliedAlpha: false, antialias: false });
    let draw = null;
    if (gl) {
      const vs = 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}';
      const fs = `precision mediump float;uniform vec2 r,m;uniform float t;uniform vec3 a,b,c;
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec2 uv=gl_FragCoord.xy/r;float k=r.x/r.y;vec2 q=vec2(uv.x*k,uv.y);
vec2 mm=vec2(m.x*k,m.y);float g=smoothstep(.75,0.,distance(q,mm));
float w=.5+.5*sin(q.x*2.1+t*.25)*sin(q.y*2.7-t*.2);
vec3 col=mix(a,b,g*.55+w*.12);col=mix(col,c,(1.-uv.y)*.10*(1.-g));
col+=(h(gl_FragCoord.xy+t)-.5)*.035;gl_FragColor=vec4(col,1.);}`;
      const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; };
      const pr = gl.createProgram();
      gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(pr);
      if (gl.getProgramParameter(pr, gl.LINK_STATUS)) {
        gl.useProgram(pr);
        gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
        gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
        const loc = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
        const U = (n) => gl.getUniformLocation(pr, n);
        gl.uniform3fv(U('a'), tok('--color-field'));
        gl.uniform3fv(U('b'), tok('--color-field-2'));
        gl.uniform3fv(U('c'), tok('--color-accent'));
        const size = () => { const d = Math.min(devicePixelRatio, 1.5); cv.width = cv.clientWidth * d; cv.height = cv.clientHeight * d; gl.viewport(0, 0, cv.width, cv.height); gl.uniform2f(U('r'), cv.width, cv.height); };
        size(); addEventListener('resize', size);
        draw = (t, gx, gy) => { gl.uniform1f(U('t'), t); gl.uniform2f(U('m'), gx, gy); gl.drawArrays(gl.TRIANGLES, 0, 3); };
      }
    }

    let gx = 0.5, gy = 0.6, lx = 0.5, ly = 0.6;
    if (fine) hero.addEventListener('pointermove', (e) => {
      const b = hero.getBoundingClientRect();
      tx = ((e.clientX - b.left) / b.width) * 2 - 1;
      ty = ((e.clientY - b.top) / b.height) * 2 - 1;
      gx = (e.clientX - b.left) / b.width; gy = 1 - (e.clientY - b.top) / b.height;
    });
    hero.addEventListener('pointerleave', () => { tx = 0; ty = 0; gx = 0.5; gy = 0.6; });

    const tick = (now) => {
      mx += (tx - mx) * 0.06; my += (ty - my) * 0.06;
      lx += (gx - lx) * 0.05; ly += (gy - ly) * 0.05;
      const sy = Math.min(scrollY, innerHeight);
      word.style.transform = `translate3d(${(-mx * 14).toFixed(2)}px, ${(-my * 8 + sy * 0.28).toFixed(2)}px, 0)`;
      dog.style.transform = `translate3d(${(mx * 22).toFixed(2)}px, ${(my * 12 + 12 + sy * 0.12).toFixed(2)}px, 0)`;
      if (badge) badge.style.transform = `rotate(${(sy * 0.08 + mx * 4).toFixed(2)}deg)`;
      if (draw) draw((now - t0) / 1000, lx, ly);
      raf = visible ? requestAnimationFrame(tick) : 0;
    };
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible && !raf) raf = requestAnimationFrame(tick); }).observe(hero);
    raf = requestAnimationFrame(tick);
  }

  // home nav: transparent over the hero, a soft bar after it, tucked away while scrolling down
  const homeNav = document.querySelector('.home .nav');
  const homeHero = document.querySelector('.vold');
  if (homeNav && homeHero) {
    let last = scrollY, ticking = false;
    const update = () => {
      const y = scrollY, past = y > homeHero.offsetHeight - homeNav.offsetHeight;
      homeNav.classList.toggle('is-solid', past);
      homeNav.classList.toggle('is-hidden', past && y > last + 2 && document.getElementById('sheet')?.hidden !== false);
      if (y < last - 2 || !past) homeNav.classList.remove('is-hidden');
      last = y; ticking = false;
    };
    addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    update();
  }

  // flow: sections lose their own background; the page takes the colour of the section in the middle of the screen
  const flowSecs = [...document.querySelectorAll('main > section, body > .foot')];
  if (flowSecs.length && 'IntersectionObserver' in window) {
    const body = document.body;
    const base = getComputedStyle(body).backgroundColor;
    flowSecs.forEach((s) => {
      const c = getComputedStyle(s).backgroundColor;
      s.dataset.flow = (c === 'transparent' || c === 'rgba(0, 0, 0, 0)') ? base : c;
    });
    const first = flowSecs[0];
    body.style.transition = 'none';
    body.style.backgroundColor = first.dataset.flow;
    document.documentElement.classList.add('flow');
    requestAnimationFrame(() => requestAnimationFrame(() => { body.style.transition = ''; }));
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) body.style.backgroundColor = e.target.dataset.flow; });
    }, { rootMargin: '-48% 0px -48% 0px' });
    flowSecs.forEach((s) => io.observe(s));
  }
})();
