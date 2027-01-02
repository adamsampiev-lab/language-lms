// Short terms and privacy text shown at sign-up. A draft: have it checked before taking payments.
import { useI18n } from '../i18n';
import { Crumbs, Panel, Shell } from '../components/shell';
import { useA } from '../acc-strings';

const TEXT: Record<string, string[]> = {
  ru: [
    'Юср — приложение для изучения арабского языка. Регистрируясь, вы соглашаетесь с этими условиями.',
    'Какие данные мы храним: имя, email, дату регистрации, срок доступа, ваше сообщение об оплате, время уроков с репетитором и ваши ответы о них. Пароль хранит сервис входа Google Firebase, мы его не видим. Прогресс уроков хранится на вашем устройстве.',
    'Зачем: чтобы вы могли войти, получить доступ к урокам и заниматься с репетитором. Данные не продаются и не передаются третьим лицам, кроме Google Firebase (хостинг и база данных).',
    'Запись на обучение по ссылке: мы храним имя, телефон, имя и возраст ребёнка, цель, уровень и удобное время. Их видят только репетитор, к которому вы записались, и администратор. Они нужны, чтобы подобрать группу и связаться с вами.',
    'Оплата: переводом по реквизитам репетитора. Доступ включается после проверки оплаты.',
    'Удаление: напишите репетитору, и мы удалим аккаунт и данные.',
  ],
  en: [
    'Yusr is an app for learning Arabic. By signing up you accept these terms.',
    'What we keep: your name, email, sign-up date, access period, your payment notice, the time of lessons with a tutor and your answers about them. Your password is kept by Google Firebase sign-in; we never see it. Lesson progress stays on your device.',
    'Why: so you can sign in, get access to lessons and study with a tutor. Your data is not sold or shared, except with Google Firebase (hosting and database).',
    "Sign-up for lessons by a link: we keep the name, phone, a child's name and age, the goal, level and suitable time. Only the tutor you applied to and the admin see them. They are needed to find a group and to contact you.",
    "Payment: by transfer to the tutor's details. Access is switched on after the payment is checked.",
    'Deletion: write to your tutor and we delete your account and data.',
  ],
  ar: [
    'يُسر تطبيق لتعلّم اللغة العربية. بالتسجيل توافق على هذه الشروط.',
    'ما نحفظه: الاسم والبريد وتاريخ التسجيل ومدة الوصول وإشعار الدفع ووقت الدروس مع المعلّم وإجاباتك عنها. كلمة المرور يحفظها Google Firebase ولا نراها. تقدّم الدروس يبقى على جهازك.',
    'لماذا: لتدخل وتصل إلى الدروس وتدرس مع معلّم. لا نبيع بياناتك ولا نشاركها إلا مع Google Firebase.',
    'التسجيل في الدروس عبر الرابط: نحفظ الاسم والهاتف واسم الطفل وعمره والهدف والمستوى والوقت المناسب. لا يراها إلا المعلّم الذي سجّلت عنده والمدير، لاختيار مجموعة والتواصل معك.',
    'الدفع: بالتحويل إلى حساب المعلّم، ويُفعَّل الوصول بعد التحقق.',
    'الحذف: راسل معلّمك فنحذف حسابك وبياناتك.',
  ],
};

export function Terms() {
  const { t, lang } = useI18n();
  const a = useA();
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('terms')]]} />
      <h1 className="display page-title">{a('terms')}</h1>
      <Panel className="terms">
        {TEXT[lang].map((p, i) => (
          <p key={i}>{p}</p>
        ))}
      </Panel>
    </Shell>
  );
}
