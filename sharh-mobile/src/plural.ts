// Counted words in three languages: 1 юнит, 2 юнита, 5 юнитов · 1 unit, 2 units · وَحْدَةٌ واحِدَةٌ, وَحْدَتانِ, ٣ وَحَداتٍ, ١١ وَحْدَةً
type Forms = { ru: [string, string, string]; en: [string, string]; ar: [string, string, string, string] };
const W: Record<'unit' | 'lesson' | 'step', Forms> = {
  step: { ru: ['шаг', 'шага', 'шагов'], en: ['step', 'steps'], ar: ['خُطْوَةٌ', 'خُطْوَتانِ', 'خُطُواتٍ', 'خُطْوَةً'] },
  unit: { ru: ['юнит', 'юнита', 'юнитов'], en: ['unit', 'units'], ar: ['وَحْدَةٌ', 'وَحْدَتانِ', 'وَحَداتٍ', 'وَحْدَةً'] },
  lesson: { ru: ['урок', 'урока', 'уроков'], en: ['lesson', 'lessons'], ar: ['دَرْسٌ', 'دَرْسانِ', 'دُرُوسٍ', 'دَرْسًا'] },
};
export function count(n: number, w: keyof typeof W, lang: string): string {
  const f = W[w];
  if (lang === 'ru') {
    const a = n % 10, b = n % 100;
    return `${n} ${a === 1 && b !== 11 ? f.ru[0] : a >= 2 && a <= 4 && (b < 12 || b > 14) ? f.ru[1] : f.ru[2]}`;
  }
  if (lang === 'ar') {
    if (n === 1) return f.ar[0];
    if (n === 2) return f.ar[1];
    const b = n % 100;
    return `${n} ${b >= 3 && b <= 10 ? f.ar[2] : f.ar[3]}`;
  }
  return `${n} ${n === 1 ? f.en[0] : f.en[1]}`;
}
