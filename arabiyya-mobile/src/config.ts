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
 *  e.g. '1 000 ₽', '20 USD'. Empty = "price on request". Payment is a manual transfer to the details
 *  the admin fills in on the Payments page; a tutor or the admin confirms it on the student's card. */
export const PRICING = {
  selfStudyMonth: '450 ₽', // self-study, per month
  selfStudyAmount: 450, // the same as a number, offered when a payment is confirmed
  liveHour: '', // lesson with a tutor, per hour
  trialDays: 7, // free days after sign-up
  freeUnit: 'b1u01', // open without payment, even without an account…
  freeLessons: 5, // …only its first lessons once the admin switches the access rule on (Users page)
  paywall: true, // lock the rest after the trial (only with Firebase; the demo never locks)
};
