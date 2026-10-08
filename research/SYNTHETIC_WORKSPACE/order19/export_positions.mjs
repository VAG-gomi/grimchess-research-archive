import { CHALLENGE_POSITIONS } from '../src/src/simulator/BenchmarkSuite.ts';
import { writeFileSync } from 'node:fs';
writeFileSync(new URL('./positions.json', import.meta.url), JSON.stringify(CHALLENGE_POSITIONS, null, 2) + '\n');
console.log(JSON.stringify({count: CHALLENGE_POSITIONS.length, first: CHALLENGE_POSITIONS[0], last: CHALLENGE_POSITIONS.at(-1)}, null, 2));
