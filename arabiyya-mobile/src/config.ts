// App identity. Change the name here and it changes everywhere (title, install name, header).
export const APP = {
  name: 'Yusr',
  nameAr: 'يُسر',
  nameRu: 'Юср',
};

/** The tutor's contacts and standing meeting rooms. Leave a value empty to hide that option.
 *  Rooms: paste a permanent meeting link (Zoom personal room, Google Meet, Telemost, Jitsi). */
export const TUTOR = {
  name: 'Arabic Talk',
  instagram: 'arabictalkch',
  telegram: 'adamsampi', // t.me/<name>
  whatsapp: '', // phone in international format, digits only, e.g. 905551112233
  email: '', // tutor's email for bookings and homework; empty = the student's mail app asks for the address
  rooms: {
    zoom: '',
    meet: '',
    telemost: '',
    jitsi: 'https://meet.jit.si/Yusr-ArabicTalk',
  } as Record<string, string>,
};

/** Plans and payment (shown on /pricing). Prices are text, so write them as you want them shown,
 *  e.g. '1 000 ₽', '20 USD'. Empty = "price on request". Payment is a manual transfer: the student
 *  taps "I've paid", a tutor or the admin sees it on the Users page and switches access on. */
export const PRICING = {
  selfStudyMonth: '450 ₽', // self-study, per month
  liveHour: '', // lesson with a tutor, per hour
  trialDays: 7, // free days after sign-up
  freeUnits: ['b1u01'], // always open, even without an account
  paywall: true, // lock other units after the trial (only with Firebase; the demo never locks)
  payment: {
    // shown under "How to pay"; leave empty to show "the tutor will send the details"
    details: '',
  },
};
