const VS = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';

export const BASE = `precision highp float;
uniform vec2 R;uniform float L;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;mat2 m=mat2(1.6,1.2,-1.2,1.6);for(int i=0;i<5;i++){s+=a*n(p);p=m*p;a*=.5;}return s;}
float H(vec2 p){vec2 q=vec2(fbm(p*1.1),fbm(p*1.1+vec2(5.2,1.3)));float v=fbm(p*1.8+q*1.9);
v+=.14*fbm(p*8.+q)+.05*fbm(p*34.);v+=L*.03*sin((p.y*.9+q.x*.7)*24.);return v;}
void main(){vec2 p=(gl_FragCoord.xy-.5*R)/R.y*1.7;float e=1.2/R.y;float c=H(p);
vec2 g=vec2(H(p+vec2(e,0))-c,H(p+vec2(0,e))-c)/e*.026;gl_FragColor=vec4(clamp(g*.5+.5,0.,1.),c,1.);}`;

export const FS = `precision highp float;
uniform vec2 R;uniform float T,L;uniform vec4 W[8];uniform vec2 P;uniform sampler2D S;
void main(){vec2 uv=gl_FragCoord.xy/R;vec2 p=(gl_FragCoord.xy-.5*R)/R.y;vec4 b=texture2D(S,uv);
vec2 g=(b.xy-.5)*2.;float hgt=b.z;float rim=0.;
for(int i=0;i<8;i++){vec4 w=W[i];float age=T-w.z;if(age<0.||age>4.5||w.w<=0.)continue;
vec2 d=p-w.xy;float r=length(d)+1e-4;float x=r-age*.3;float env=exp(-x*x*240.)*exp(-age*.95)*w.w/(1.+r*2.);
float s=sin(x*46.);g+=d/r*env*(46.*cos(x*46.)-480.*x*s)*.0065;rim+=env*pow(max(s,0.),8.);}
vec3 nm=normalize(vec3(-g*2.2,1.));float a=T*.05+.6;vec3 l=normalize(vec3(cos(a)-P.x*.6,sin(a)*.7+P.y*.4,.3));
float df=max(dot(nm,l),0.);float sp=pow(max(dot(reflect(-l,nm),vec3(0,0,1)),0.),28.);
vec3 lo=mix(vec3(.018,.07,.056),vec3(.71,.77,.7),L);vec3 hi=mix(vec3(.12,.4,.32),vec3(.99,.962,.905),L);
vec3 col=mix(lo,hi,smoothstep(.25,.85,hgt))*mix(.34+1.05*df,.62+.5*df,L)+sp*mix(vec3(.22,.18,.1),vec3(.1),L);
vec3 sf=vec3(.949,.69,.208);col+=sf*smoothstep(.15,.9,length(g))*pow(df,2.)*mix(.55,.22,L);
col+=sf*rim*mix(1.15,.8,L)*(.4+.6*df);float v=1.-mix(.6,.25,L)*dot(uv-.5,uv-.5)*2.;
gl_FragColor=vec4(col*v,1.);}`;

function shader(gl, type, src) {
  const s = gl.createShader(type);
  gl.shaderSource(s, src);
  gl.compileShader(s);
  return gl.getShaderParameter(s, gl.COMPILE_STATUS) ? s : null;
}

function program(gl, fs) {
  const p = gl.createProgram();
  const v = shader(gl, gl.VERTEX_SHADER, VS);
  const f = shader(gl, gl.FRAGMENT_SHADER, fs);
  if (!v || !f) return null;
  gl.attachShader(p, v);
  gl.attachShader(p, f);
  gl.bindAttribLocation(p, 0, 'a');
  gl.linkProgram(p);
  return gl.getProgramParameter(p, gl.LINK_STATUS) ? p : null;
}

const isLight = () => {
  const t = document.documentElement.dataset.theme;
  return t ? t === 'light' : matchMedia('(prefers-color-scheme: light)').matches;
};

const BAKE = 0.5;

export function init(host) {
  const still = host.dataset.still;
  const saveData = navigator.connection && navigator.connection.saveData;
  if (!still && (matchMedia('(prefers-reduced-motion: reduce)').matches || saveData)) return;
  const start = () => run(host, still);
  if (still) return start();
  if (host.querySelector('.hero-photo') && !isLight()) {
    const wait = () => { if (!isLight()) return; mo.disconnect(); mq.removeEventListener('change', wait); start(); };
    const mo = new MutationObserver(wait);
    const mq = matchMedia('(prefers-color-scheme: light)');
    mo.observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
    mq.addEventListener('change', wait);
    return;
  }
  const idle = () => ('requestIdleCallback' in window ? requestIdleCallback(start, { timeout: 1500 }) : setTimeout(start, 300));
  if (document.readyState === 'complete') idle(); else addEventListener('load', idle, { once: true });
}

function run(host, still) {
  const cv = document.createElement('canvas');
  cv.className = 'stone-gl';
  cv.setAttribute('aria-hidden', 'true');
  const gl = cv.getContext('webgl', { antialias: false, alpha: false, preserveDrawingBuffer: !!still, powerPreference: 'low-power' });
  if (!gl) return;
  const info = gl.getExtension('WEBGL_debug_renderer_info');
  const renderer = info ? String(gl.getParameter(info.UNMASKED_RENDERER_WEBGL)) : '';
  if (!still && /swiftshader|llvmpipe|software|basic render/i.test(renderer)) return;
  const base = program(gl, BASE);
  const main = program(gl, FS);
  if (!base || !main) return;
  host.appendChild(cv);
  const buf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);
  gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  const tex = gl.createTexture();
  const fb = gl.createFramebuffer();
  const u = (p, n) => gl.getUniformLocation(p, n);
  const U = { R: u(main, 'R'), T: u(main, 'T'), L: u(main, 'L'), W: u(main, 'W'), P: u(main, 'P'), S: u(main, 'S'), bR: u(base, 'R'), bL: u(base, 'L') };
  const mobile = matchMedia('(pointer: coarse)').matches;
  const dpr = Math.min(devicePixelRatio || 1, 1.5);
  const waves = new Float32Array(32);
  let slot = 0, w = 0, h = 0, light = isLight(), raf = 0, visible = true, last = 0, lastSpawn = { x: 9, y: 9, t: -9 };
  const t0 = performance.now();
  const now = () => (performance.now() - t0) / 1000;
  const ptr = { x: 0, y: 0, tx: 0, ty: 0 };

  const bake = () => {
    const bw = Math.max(1, Math.round(w * BAKE)), bh = Math.max(1, Math.round(h * BAKE));
    gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, bw, bh, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
    [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER].forEach((k) => gl.texParameteri(gl.TEXTURE_2D, k, gl.LINEAR));
    [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T].forEach((k) => gl.texParameteri(gl.TEXTURE_2D, k, gl.CLAMP_TO_EDGE));
    gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0);
    gl.viewport(0, 0, bw, bh);
    gl.useProgram(base);
    gl.uniform2f(U.bR, bw, bh);
    gl.uniform1f(U.bL, light ? 1 : 0);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  };

  const size = () => {
    const r = host.getBoundingClientRect();
    const nw = Math.max(1, Math.round(r.width * dpr)), nh = Math.max(1, Math.round(r.height * dpr));
    if (nw === w && nh === h) return;
    w = cv.width = nw;
    h = cv.height = nh;
    bake();
  };

  const toStone = (cx, cy) => {
    const r = host.getBoundingClientRect();
    return { x: ((cx - r.left) * dpr - 0.5 * w) / h, y: (0.5 * h - (cy - r.top) * dpr) / h };
  };

  const spawn = (x, y, strength, t) => {
    waves.set([x, y, t, strength], slot * 4);
    slot = (slot + 1) % 8;
    lastSpawn = { x, y, t };
  };

  const frame = (ms) => {
    raf = 0;
    if (!visible) return;
    if (mobile && ms - last < 32) { raf = requestAnimationFrame(frame); return; }
    last = ms;
    const t = now();
    if (mobile || still) {
      const a = t * 0.35;
      const x = Math.sin(a) * 0.55, y = Math.sin(a * 1.7) * 0.25;
      if (t - lastSpawn.t > 1.6) spawn(x, y, 0.8, t);
    }
    ptr.x += (ptr.tx - ptr.x) * 0.05;
    ptr.y += (ptr.ty - ptr.y) * 0.05;
    gl.viewport(0, 0, w, h);
    gl.useProgram(main);
    gl.activeTexture(gl.TEXTURE0);
    gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.uniform1i(U.S, 0);
    gl.uniform2f(U.R, w, h);
    gl.uniform1f(U.T, t);
    gl.uniform1f(U.L, light ? 1 : 0);
    gl.uniform2f(U.P, ptr.x, ptr.y);
    gl.uniform4fv(U.W, waves);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    if (!cv.classList.contains('on')) cv.classList.add('on');
    if (!still) raf = requestAnimationFrame(frame);
  };

  const kick = () => { if (!raf && visible) raf = requestAnimationFrame(frame); };
  size();

  if (still) {
    const s = still.split(',').map(Number);
    for (let i = 0; i + 2 < s.length; i += 3) spawn(s[i], s[i + 1], 0.9, -s[i + 2]);
    frame(0);
    host.dataset.ready = '1';
    return;
  }

  host.addEventListener('pointermove', (e) => {
    if (e.pointerType !== 'mouse') return;
    const p = toStone(e.clientX, e.clientY);
    const r = host.getBoundingClientRect();
    ptr.tx = (e.clientX - r.left) / r.width - 0.5;
    ptr.ty = 0.5 - (e.clientY - r.top) / r.height;
    const t = now();
    if (Math.hypot(p.x - lastSpawn.x, p.y - lastSpawn.y) > 0.09 || t - lastSpawn.t > 0.6) spawn(p.x, p.y, 1, t);
    kick();
  }, { passive: true });
  host.addEventListener('pointerdown', (e) => { const p = toStone(e.clientX, e.clientY); spawn(p.x, p.y, 1.3, now()); kick(); }, { passive: true });

  const shown = () => !host.querySelector('.hero-photo') || isLight();
  let inView = true;
  new IntersectionObserver(([en]) => { inView = en.isIntersecting; visible = inView && !document.hidden && shown(); kick(); }).observe(host);
  document.addEventListener('visibilitychange', () => { visible = inView && !document.hidden && shown(); kick(); });
  let rt = 0;
  addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(() => { size(); kick(); }, 150); }, { passive: true });
  const retheme = () => { const l = isLight(); visible = inView && !document.hidden && shown(); if (l !== light) { light = l; bake(); kick(); } };
  new MutationObserver(retheme).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  matchMedia('(prefers-color-scheme: light)').addEventListener('change', retheme);
  spawn(-0.2, 0.05, 0.9, now() + 0.2);
  kick();
}
