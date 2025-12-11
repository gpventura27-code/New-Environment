const { execSync } = require('child_process');
try {
  const out = execSync('node assistant_test.js', { encoding: 'utf8' }).trim();
  if (out === 'ASSISTANT_OK_v1') {
    console.log('PASS');
    process.exit(0);
  } else {
    console.error('FAIL: got:', JSON.stringify(out));
    process.exit(2);
  }
} catch (e) {
  console.error('ERROR', e.message);
  process.exit(3);
}
