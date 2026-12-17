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
    },
};
