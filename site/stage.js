// A small 3D stage for the "theater" figures of the cards: glowing points, lines and translucent surfaces,
// an orbit camera the reader can turn, and a projection to place HTML labels over the picture.
// Plain WebGL, no dependency, nothing loaded from the network. Styles are in site/stage.css.
//
//   var stage = Stage.create(canvas);            // null when the browser has no WebGL
//   var dots = stage.points({ pos, color, size });   // Float32Array: xyz per point, rgba per point, diameter
//   dots.maxSize = 6;                                 // optional: largest width of a dot on screen, in CSS pixels
//   var rays = stage.lines({ pos, color });           // two vertices per segment
//   var skin = stage.mesh({ pos, normal, index, color: [r, g, b, a] });
//   dots.alpha = 0.5; dots.set({ ... }); stage.camera.yaw = 1; stage.render();
//   stage.project([x, y, z])  ->  { x, y, visible } in CSS pixels of the canvas
//
// Everything is drawn without a depth test, as light on a dark background: points and lines add up, a surface is
// a pane of tinted glass. Distance is shown by fog and by the size of the points. A point is a disc with a sharp
// edge; a negative diameter draws a soft glow of that width instead, to put a halo behind a point.
(function () {
  "use strict";

  // ---- 4 x 4 matrices, column-major, as WebGL wants them ----
  function perspective(fovy, aspect, near, far) {
    var f = 1 / Math.tan(fovy / 2), nf = 1 / (near - far);
    return [f / aspect, 0, 0, 0, 0, f, 0, 0, 0, 0, (far + near) * nf, -1, 0, 0, 2 * far * near * nf, 0];
  }
  function sub(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function unit(a) { var l = Math.sqrt(dot(a, a)) || 1; return [a[0] / l, a[1] / l, a[2] / l]; }
  function lookAt(eye, target, up) {
    var z = unit(sub(eye, target)), x = unit(cross(up, z)), y = cross(z, x);
    return [x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -dot(x, eye), -dot(y, eye), -dot(z, eye), 1];
  }
  function multiply(a, b) {
    var out = new Array(16);
    for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++) {
      out[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3];
    }
    return out;
  }

  var FOG = "float fog(vec3 p) { return clamp((uFog.y - distance(p, uEye)) / (uFog.y - uFog.x), 0.0, 1.0); }";
  var POINT_VS =
    "attribute vec3 aPos; attribute vec4 aColor; attribute float aSize;" +
    "uniform mat4 uMVP; uniform vec3 uEye; uniform vec2 uFog; uniform float uScale; uniform float uAlpha;" +
    "uniform float uMaxSize; varying vec4 vColor; varying float vSize; varying float vSoft;" + FOG +
    "void main() { gl_Position = uMVP * vec4(aPos, 1.0);" +
    "  vColor = vec4(aColor.rgb, aColor.a * uAlpha * fog(aPos));" +
    "  vSoft = step(aSize, 0.0);" +
    "  vSize = clamp(abs(aSize) * uScale / max(gl_Position.w, 0.001), 2.0, mix(uMaxSize, 4096.0, vSoft));" +
    "  gl_PointSize = vSize + 2.0 * (1.0 - vSoft); }";
  // A dot is a disc with a sharp edge: vSize is its diameter in pixels of the screen, its sprite is two pixels
  // wider, and the edge is smoothed over one pixel. A glow (negative diameter) fades from its centre to its rim
  // and has no edge.
  var POINT_FS =
    "precision mediump float; varying vec4 vColor; varying float vSize; varying float vSoft;" +
    "void main() { float d = length(gl_PointCoord * 2.0 - 1.0); if (d > 1.0) discard;" +
    "  float px = d * (0.5 * vSize + 1.0 - vSoft); float disc = clamp(0.5 * vSize + 0.5 - px, 0.0, 1.0);" +
    "  float glow = (1.0 - d * d) * (1.0 - d * d);" +
    "  float a = vColor.a * mix(disc, glow, vSoft); gl_FragColor = vec4(vColor.rgb * a, a); }";
  var LINE_VS =
    "attribute vec3 aPos; attribute vec4 aColor;" +
    "uniform mat4 uMVP; uniform vec3 uEye; uniform vec2 uFog; uniform float uAlpha; varying vec4 vColor;" + FOG +
    "void main() { gl_Position = uMVP * vec4(aPos, 1.0); vColor = vec4(aColor.rgb, aColor.a * uAlpha * fog(aPos)); }";
  var LINE_FS =
    "precision mediump float; varying vec4 vColor;" +
    "void main() { gl_FragColor = vec4(vColor.rgb * vColor.a, vColor.a); }";
  var MESH_VS =
    "attribute vec3 aPos; attribute vec3 aNormal;" +
    "uniform mat4 uMVP; uniform vec3 uEye; uniform vec2 uFog; varying vec3 vN; varying vec3 vV; varying float vFog;" + FOG +
    "void main() { gl_Position = uMVP * vec4(aPos, 1.0); vN = aNormal; vV = uEye - aPos; vFog = fog(aPos); }";
  var MESH_FS =
    "precision mediump float; uniform vec4 uColor; uniform float uAlpha;" +
    "varying vec3 vN; varying vec3 vV; varying float vFog;" +
    "void main() { float facing = abs(dot(normalize(vN), normalize(vV)));" +
    "  float a = uColor.a * uAlpha * vFog * (0.45 + 0.55 * (1.0 - facing));" +
    "  gl_FragColor = vec4(uColor.rgb * a, a); }";

  function create(canvas, options) {
    options = options || {};
    var gl = null;
    try {
      gl = canvas.getContext("webgl", { antialias: true, alpha: false, premultipliedAlpha: true }) ||
           canvas.getContext("experimental-webgl");
    } catch (e) { gl = null; }
    if (!gl) return null;

    function compile(type, source) {
      var shader = gl.createShader(type);
      gl.shaderSource(shader, source); gl.compileShader(shader);
      if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(shader));
      return shader;
    }
    function program(vs, fs, attributes, uniforms) {
      var p = gl.createProgram();
      gl.attachShader(p, compile(gl.VERTEX_SHADER, vs)); gl.attachShader(p, compile(gl.FRAGMENT_SHADER, fs));
      gl.linkProgram(p);
      if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
      var out = { id: p, a: {}, u: {} };
      attributes.forEach(function (name) { out.a[name] = gl.getAttribLocation(p, name); });
      uniforms.forEach(function (name) { out.u[name] = gl.getUniformLocation(p, name); });
      return out;
    }
    var progs;
    try {
      progs = {
        points: program(POINT_VS, POINT_FS, ["aPos", "aColor", "aSize"], ["uMVP", "uEye", "uFog", "uScale", "uAlpha", "uMaxSize"]),
        lines: program(LINE_VS, LINE_FS, ["aPos", "aColor"], ["uMVP", "uEye", "uFog", "uAlpha"]),
        mesh: program(MESH_VS, MESH_FS, ["aPos", "aNormal"], ["uMVP", "uEye", "uFog", "uColor", "uAlpha"])
      };
    } catch (e) { return null; }

    var background = options.background || [0.02, 0.027, 0.05];
    var layers = [];
    var stage = {
      gl: gl,
      camera: { target: [0, 0, 0], yaw: 0.6, pitch: 0.35, dist: 10, fov: 0.75 },
      fog: { near: 20, far: 80 },
      width: 0, height: 0
    };
    var mvp = null, eye = [0, 0, 1];

    function buffer(target, data, usage) {
      var b = gl.createBuffer();
      gl.bindBuffer(target, b); gl.bufferData(target, data, usage || gl.DYNAMIC_DRAW);
      return b;
    }
    function refill(target, b, data) { gl.bindBuffer(target, b); gl.bufferData(target, data, gl.DYNAMIC_DRAW); }

    function layer(kind, data) {
      var l = { kind: kind, alpha: 1, visible: true, count: 0, buffers: {}, maxSize: 0 };
      l.set = function (d) {
        Object.keys(d).forEach(function (key) {
          if (key === "color" && kind === "mesh") { l.color = d.color; return; }
          var target = key === "index" ? gl.ELEMENT_ARRAY_BUFFER : gl.ARRAY_BUFFER;
          if (l.buffers[key]) refill(target, l.buffers[key], d[key]); else l.buffers[key] = buffer(target, d[key]);
        });
        if (d.index) l.count = d.index.length;
        else if (d.pos && kind !== "mesh") l.count = d.pos.length / 3;
        return l;
      };
      l.set(data);
      layers.push(l);
      return l;
    }
    stage.points = function (data) { return layer("points", data); };
    stage.lines = function (data) { return layer("lines", data); };
    stage.mesh = function (data) { return layer("mesh", data); };

    stage.eye = function () {
      var c = stage.camera, cp = Math.cos(c.pitch);
      return [c.target[0] + c.dist * cp * Math.cos(c.yaw), c.target[1] + c.dist * cp * Math.sin(c.yaw),
              c.target[2] + c.dist * Math.sin(c.pitch)];
    };

    // Size of the drawing buffer follows the size of the canvas on the page. Returns true when it changed.
    stage.resize = function () {
      var ratio = Math.min(window.devicePixelRatio || 1, 2);
      var w = Math.max(1, Math.round(canvas.clientWidth * ratio)), h = Math.max(1, Math.round(canvas.clientHeight * ratio));
      stage.width = canvas.clientWidth; stage.height = canvas.clientHeight;
      if (canvas.width === w && canvas.height === h) return false;
      canvas.width = w; canvas.height = h;
      return true;
    };

    function bind(location, buf, size) {
      gl.bindBuffer(gl.ARRAY_BUFFER, buf);
      gl.enableVertexAttribArray(location);
      gl.vertexAttribPointer(location, size, gl.FLOAT, false, 0, 0);
    }

    stage.render = function () {
      stage.resize();
      var c = stage.camera;
      eye = stage.eye();
      var proj = perspective(c.fov, canvas.width / canvas.height, 0.1, 600);
      mvp = multiply(proj, lookAt(eye, c.target, [0, 0, 1]));
      gl.viewport(0, 0, canvas.width, canvas.height);
      gl.clearColor(background[0], background[1], background[2], 1);
      gl.clear(gl.COLOR_BUFFER_BIT);
      gl.disable(gl.DEPTH_TEST);
      gl.enable(gl.BLEND);
      var scale = canvas.height / (2 * Math.tan(c.fov / 2));
      // surfaces first (glass over the background), then the light of lines and points on top
      ["mesh", "lines", "points"].forEach(function (kind) {
        var p = progs[kind];
        gl.useProgram(p.id);
        gl.uniformMatrix4fv(p.u.uMVP, false, new Float32Array(mvp));
        gl.uniform3f(p.u.uEye, eye[0], eye[1], eye[2]);
        gl.uniform2f(p.u.uFog, stage.fog.near, stage.fog.far);
        if (kind === "mesh") gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); else gl.blendFunc(gl.ONE, gl.ONE);
        if (kind === "points") gl.uniform1f(p.u.uScale, scale);
        layers.forEach(function (l) {
          if (l.kind !== kind || !l.visible || l.alpha <= 0.002 || !l.count) return;
          gl.uniform1f(p.u.uAlpha, l.alpha);
          if (kind === "points") gl.uniform1f(p.u.uMaxSize, l.maxSize > 0 ? l.maxSize * canvas.width / Math.max(1, canvas.clientWidth) : 4096);
          bind(p.a.aPos, l.buffers.pos, 3);
          if (kind === "mesh") {
            bind(p.a.aNormal, l.buffers.normal, 3);
            gl.uniform4f(p.u.uColor, l.color[0], l.color[1], l.color[2], l.color[3]);
            gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, l.buffers.index);
            gl.drawElements(gl.TRIANGLES, l.count, gl.UNSIGNED_SHORT, 0);
          } else {
            bind(p.a.aColor, l.buffers.color, 4);
            if (kind === "points") { bind(p.a.aSize, l.buffers.size, 1); gl.drawArrays(gl.POINTS, 0, l.count); }
            else gl.drawArrays(gl.LINES, 0, l.count);
          }
        });
      });
    };

    // Where a point of space falls on the canvas, in CSS pixels. Valid after a render.
    stage.project = function (p) {
      if (!mvp) return { x: 0, y: 0, visible: false };
      var x = mvp[0] * p[0] + mvp[4] * p[1] + mvp[8] * p[2] + mvp[12];
      var y = mvp[1] * p[0] + mvp[5] * p[1] + mvp[9] * p[2] + mvp[13];
      var w = mvp[3] * p[0] + mvp[7] * p[1] + mvp[11] * p[2] + mvp[15];
      if (w <= 0.05) return { x: 0, y: 0, visible: false };
      var sx = (x / w * 0.5 + 0.5) * stage.width, sy = (1 - (y / w * 0.5 + 0.5)) * stage.height;
      return { x: sx, y: sy, visible: sx > -40 && sx < stage.width + 40 && sy > -40 && sy < stage.height + 40 };
    };

    // The reader turns the scene by dragging sideways (and up or down with a mouse). A touch that moves up or down
    // scrolls the page: the canvas needs "touch-action: pan-y" in its style. Arrow keys turn it too.
    stage.enableDrag = function (onTurn) {
      var last = null;
      canvas.addEventListener("pointerdown", function (e) {
        last = { x: e.clientX, y: e.clientY };
        if (canvas.setPointerCapture) { try { canvas.setPointerCapture(e.pointerId); } catch (err) { /* ignore */ } }
      });
      canvas.addEventListener("pointermove", function (e) {
        if (!last) return;
        var dx = e.clientX - last.x, dy = e.clientY - last.y;
        last = { x: e.clientX, y: e.clientY };
        onTurn(-dx * 0.006, e.pointerType === "touch" ? 0 : dy * 0.004);
      });
      ["pointerup", "pointercancel", "pointerleave"].forEach(function (name) {
        canvas.addEventListener(name, function () { last = null; });
      });
      canvas.addEventListener("keydown", function (e) {
        var step = { ArrowLeft: [-0.12, 0], ArrowRight: [0.12, 0], ArrowUp: [0, 0.08], ArrowDown: [0, -0.08] }[e.key];
        if (!step) return;
        e.preventDefault();
        onTurn(step[0], step[1]);
      });
    };

    return stage;
  }

  window.Stage = { create: create };
})();
