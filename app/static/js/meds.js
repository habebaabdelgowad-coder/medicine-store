// Demo catalog: [name, price in EGP, needs prescription, description]
const meds = [
  ['Paracetamol 500 mg', 25, false, 'Pain and fever relief'],
  ['Vitamin C 1000 mg', 90, false, 'Dietary supplement'],
  ['Amoxicillin 500 mg', 60, true, 'Antibiotic (penicillin group)'],
  ['Ibuprofen 400 mg', 40, false, 'Pain and inflammation relief'],
  ['Cetirizine 10 mg', 35, false, 'Allergy symptom relief'],
  ['Loratadine 10 mg', 38, false, 'Allergy symptom relief'],
  ['Omeprazole 20 mg', 55, false, 'Reduces stomach acid'],
  ['Antacid suspension', 45, false, 'Heartburn relief'],
  ['Oral rehydration salts', 20, false, 'Replaces fluids and salts'],
  ['Cough syrup (guaifenesin)', 42, false, 'For cough with mucus'],
  ['Saline nasal spray', 50, false, 'Relieves a blocked nose'],
  ['Vitamin D3 1000 IU', 110, false, 'Dietary supplement'],
  ['Zinc 25 mg', 70, false, 'Dietary supplement'],
  ['Azithromycin 500 mg', 95, true, 'Antibiotic'],
  ['Metformin 500 mg', 48, true, 'For type 2 diabetes'],
  ['Amlodipine 5 mg', 65, true, 'For high blood pressure']
];

// Allergies saved after login, and the medicines that conflict with them
const allergies = () => JSON.parse(localStorage.getItem('allergies') || '[]');
const conflicts = name => allergies().filter(a =>
  name.toLowerCase().includes(a.toLowerCase()) || (a === 'Penicillin' && name.includes('Amoxicillin')));
