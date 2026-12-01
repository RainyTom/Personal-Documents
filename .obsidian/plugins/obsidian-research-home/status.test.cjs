const { test } = require('node:test');
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { runInNewContext } = require('node:vm');
const { join } = require('node:path');
const pluginModule = { exports: {} };
runInNewContext(readFileSync(join(__dirname, 'main.js'), 'utf8'), {
  module: pluginModule,
  require: () => ({ Plugin: class {}, BasesView: class {} }),
});
const { isRead, setRead } = pluginModule.exports;

test('existing read stages display correctly and no-op saves do not downgrade them', () => {
  for (const [status, checked] of [['inbox', false], ['skimmed', false], ['read', true], ['processed', true]]) {
    const fm = { type: 'paper', status, title: 'Paper' };
    assert.equal(isRead(fm.status), checked);
    setRead(fm, checked);
    assert.equal(fm.status, status);
  }
});

test('clicking in both directions changes only the existing status field', () => {
  const fm = { type: 'paper', status: 'skimmed', title: 'Paper', key_claim: 'Author claim' };
  setRead(fm, true);
  assert.deepEqual(fm, { type: 'paper', status: 'read', title: 'Paper', key_claim: 'Author claim' });
  setRead(fm, false);
  assert.equal(fm.status, 'inbox');
});

test('a stale row cannot write to a note changed into another type', () => {
  const fm = { type: 'concept', status: 'solid' };
  assert.throws(() => setRead(fm, true));
  assert.deepEqual(fm, { type: 'concept', status: 'solid' });
});
