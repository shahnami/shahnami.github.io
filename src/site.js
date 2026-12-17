// Preserve bookmarked sections and project links from the previous homepage.
if (location.pathname === '/' || location.pathname === '/index.html') {
  const legacy = new Map([
    ['#cv', '/nami-shah-cv.pdf'], ['#about', '/about/'], ['#experience', '/about/'],
    ['#work', '/work/'], ['#contact', '/about/']
  ])
  const project = location.hash.match(/^#project\/(monitor|relayer|solver|lending)$/)
  const destination = project ? '/work/' + project[1] + '/' : legacy.get(location.hash)
  if (destination) location.replace(destination)
}

const wave = document.querySelector('.ns .wave')
if (wave) {
  const pluck = wave.querySelector('.pluck')
  const motion = wave.querySelector('.motion')
  const lines = Array.from(wave.querySelectorAll('.traces path'))
  const reduced = matchMedia('(prefers-reduced-motion: reduce)')
  let visible = false, paused = false, frame = 0, last = 0, time = 0
  let x = 0, y = 0, targetX = 0, targetY = 0
  let pulse = 0, origin = 0.5, alternate = false

  // Delay adjacent curves slightly so a pluck travels through the bundle.
  function draw() {
    lines.forEach((line, i) => {
      const t = i / (lines.length - 1)
      const phase = time * 0.93 - t * 3.1
      const age = time - pulse - 0.58 * Math.abs(t - origin)
      const ripple = pulse && age > 0 ? 46 * Math.sin(age * 12) * Math.exp(-age * 3.4) : 0
      const dx = 19 * Math.sin(phase) + x * 59 + ripple * 0.55
      const dy = 29 * Math.tanh((10 * Math.sin(phase * 1.5) + y * 23 + ripple) / 29)
      const crest = 250 + 120 * t + dx
      line.setAttribute('d', `M-10 ${212+18*t} C115 ${253-206*t-dy} ${crest-137} ${5+320*t+dy}
        ${crest} ${43+215*t+dy} S${crest+142} ${360-430*t-dy*1.6} 585 ${80+188*t}`)
    })
  }

  function animate(now) {
    frame = requestAnimationFrame(animate)
    const dt = Math.min((now - last) / 1000, 0.05)
    if (dt < 1 / 32 && !pulse && Math.abs(targetX-x) + Math.abs(targetY-y) < 0.005) return
    last = now
    time += dt
    if (time - pulse > 2.5) pulse = 0
    const ease = 1 - Math.exp(-dt * 8)
    x += (targetX - x) * ease
    y += (targetY - y) * ease
    draw()
  }

  function update() {
    cancelAnimationFrame(frame)
    const still = paused || reduced.matches
    wave.classList.toggle('paused', paused)
    motion.hidden = reduced.matches
    motion.setAttribute('aria-label', paused ? 'Play wave' : 'Pause wave')
    pluck.setAttribute('aria-label', still ? 'Change wave shape' : 'Send a ripple through the wave')
    if (still) pulse = 0
    if (!still && visible && !document.hidden) {
      last = performance.now()
      frame = requestAnimationFrame(animate)
    }
  }

  pluck.addEventListener('pointermove', event => {
    if (event.pointerType === 'touch' || paused || reduced.matches) return
    const box = pluck.getBoundingClientRect()
    targetX = 2 * (event.clientX - box.left) / box.width - 1
    targetY = 2 * (event.clientY - box.top) / box.height - 1
  })
  pluck.addEventListener('pointerleave', () => { targetX = targetY = 0 })
  pluck.addEventListener('click', event => {
    if (paused || reduced.matches) {
      alternate = !alternate
      x = alternate ? 0.8 : -0.8
      y = alternate ? 0.6 : -0.6
      draw()
      return
    }
    const box = pluck.getBoundingClientRect()
    origin = event.detail ? (event.clientY - box.top) / box.height : 0.5
    pulse = time || 0.001
  })
  motion.addEventListener('click', () => { paused = !paused; update() })
  reduced.addEventListener('change', update)
  document.addEventListener('visibilitychange', update)
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting
    update()
  }).observe(wave)
  pluck.disabled = false
  update()
}
