import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync, statSync } from 'node:fs'

const read = path => readFileSync(path, 'utf8')
const projects = ['projects', 'studio'].flatMap(file => JSON.parse(read('src/' + file + '.json')))
const routes = projects.map(p => '/' + p.group + '/' + p.id + '/')
const page = route => read('dist' + route + 'index.html')

test('all project pages have distinct routes, context and impact', () => {
  assert.equal(new Set(routes).size, projects.length)
  for (const [i, route] of routes.entries()) {
    const html = page(route)
    assert.ok(page('/work/').includes('href="' + route + '"'))
    assert.ok(html.includes(projects[i].intro))
    assert.ok([2, 3].includes(html.match(/<li>/g)?.length))
    assert.doesNotMatch(html, /\bAscend\b|github\.com\/[^"]+\/(commit|pull)\//i)
    for (const [, url] of projects[i].links) assert.ok(html.includes('href="' + url + '"'))
  }
})

test('each page has a CV link, canonical URL and working internal links', () => {
  assert.equal(read('dist/CNAME').trim(), 'nami.sh')
  for (const route of ['/', '/work/', '/studio/', '/about/', ...routes]) {
    const html = page(route)
    assert.ok(html.includes('href="https://cv.nami.sh/"'))
    assert.ok(html.includes('rel="canonical" href="https://nami.sh' + route + '"'))
    assert.doesNotMatch(html, /GITHUB_TOKEN|CONTRIBUTIONS_GH_TOKEN|Bearer\s+gh[ps]_/)
    for (const [, href] of html.matchAll(/(?:href|src)="(\/[^"]*)"/g)) {
      const path = new URL(href, 'https://nami.sh').pathname
      assert.ok(statSync('dist' + path + (path.endsWith('/') ? 'index.html' : '')).isFile())
    }
  }
})

test('legacy CV links open the reviewed PDF', () => {
  for (const path of ['cv/index.html', 'cv.html']) {
    assert.ok(read('dist/' + path).includes('url=/nami-shah-cv.pdf'))
  }
  assert.deepEqual(readFileSync('dist/nami-shah-cv.pdf'), readFileSync('public/nami-shah-cv.pdf'))
})

test('wave keeps its controls and one accent strand', () => {
  const home = page('/')
  assert.equal(home.match(/class="thread"/g)?.length, 1)
  assert.match(home, /aria-label="Pause wave"/)
  assert.match(read('dist/site.js'), /prefers-reduced-motion/)
})

test('the favicon matches the navigation wave', () => {
  const wave = page('/').match(/class="brand".*?<path d="([^"]+)"/)[1]
  assert.ok(read('dist/favicon.svg').includes('d="' + wave + '"'))
  for (const format of ['svg', 'ico']) {
    assert.ok(page('/').includes('rel="icon" href="/favicon.' + format))
  }
})
