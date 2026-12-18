import { readFile } from 'node:fs/promises';
import { extractText, getDocumentProxy } from 'unpdf';

const buf = await readFile('dist/nami-shah-cv.pdf');
const pdf = await getDocumentProxy(new Uint8Array(buf));
const { totalPages, text } = await extractText(pdf, {mergePages:true});
const required = [
  'Nami Shah', 'Development Manager', 'cv@nami.sh', 'Summary', 'Experience', 'OpenZeppelin', 'S&P Global Ratings',
  'Development Manager Jul 2025 - Present', 'up to three engineers', 'institutional lending platform',
  'Lead Developer Jan 2024 - Jul 2025', 'OpenZeppelin Monitor',
  'Senior Developer Jan 2022 - Jan 2024', 'Full Stack Ethereum Developer Jul 2021 - Jan 2022',
  'Third Origin Dec 2025 - Present', 'MWR InfoSecurity', 'App Maven', 'Accenture', 'The Security Factory',
  'Selected Projects', 'OIF Solver', 'Bitmine', 'OpenZeppelin Relayer', 'Midnight', 'SARA',
  'Technical Skills', 'Leadership', 'Education', 'University of Warwick', 'University College Howest', 'Certifications',
  'Harvard Business School Online', 'CREST'
];
const errors=[];
const { width, height } = (await pdf.getPage(1)).getViewport({ scale: 1 });
if (Math.abs(width-595)>1 || Math.abs(height-842)>1) errors.push('Expected A4 dimensions');
if(totalPages!==1) errors.push(`Expected one A4 page, got ${totalPages}`);
if(/\bAscend\b/i.test(text)) errors.push('Confidential project name found');
let pos=0;
for(const marker of required){const found=text.indexOf(marker,pos);if(found<0) errors.push(`Missing or out of order: ${marker}`);else pos=found+marker.length;}
if(errors.length){console.error(errors.join('\n'));process.exitCode=1;}
else console.log(`PDF passed: ${totalPages} A4 page; ${required.length} ordered ATS text markers`);
