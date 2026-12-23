import re
FATHA,DAMMA,KASRA,SUKUN,SHADDA='\u064e','\u064f','\u0650','\u0652','\u0651'
VOW=set('\u064b\u064c\u064d')|{FATHA,DAMMA,KASRA}
MARK=re.compile('[\u064b-\u065f\u0670]')
ALIFS='اآىٱ'
PFX='وفبكل'
SUN=set('تثدذرزسشصضطظلن')
BARE={'في':'فِي','ماذا':'مَاذَا','لا':'لَا','ما':'مَا','يا':'يَا','لي':'لِي','ذو':'ذُو','ذي':'ذِي','فيها':'فِيهَا','فيه':'فِيهِ','إلى':'إِلَى','على':'عَلَى','هذا':'هَذَا','هذه':'هَذِهِ','من':'مِنْ','عن':'عَنْ','أنا':'أَنَا','أنت':'أَنْتَ','هو':'هُوَ','هي':'هِيَ','نعم':'نَعَمْ','شاي':'شَاي'}
def fix_word(w):
    # split into [letter, marks]
    L=[]
    for c in w:
        if MARK.match(c) and L: L[-1][1]+=c
        else: L.append([c,''])
    n=len(L)
    ar=lambda c: '\u0621'<=c<='\u064a'
    if n<2 or not all(ar(c) for c,_ in L): return w
    if any(c=='ـ' for c,_ in L): return w  # letter shapes in alphabet lessons
    plain=''.join(c for c,_ in L)
    if not any(m for _,m in L): return BARE.get(plain, w)  # unvowelled word: only common short words
    if 'لله' in plain:  # Allah: only the shadda's fatha
        return ''.join(c+m+(FATHA if c=='ل' and SHADDA in m and not any(v in m for v in VOW) else '') for c,m in L)
    long_=[False]*n   # bare و/ي used as a long vowel
    add=['']*n
    for i in range(n-1,-1,-1):
        c,m=L[i]
        nx=L[i+1] if i+1<n else None
        def vowel_from_next():
            if not nx: return ''
            nc=nx[0]
            if nc in 'اى' and not (nc=='ا' and i==n-2 and c=='و'): return FATHA
            if nc=='و' and long_[i+1]: return DAMMA
            if nc=='ي' and long_[i+1]: return KASRA
            return ''
        if c in ALIFS or c=='ـ' or c=='ة' and not m: continue
        if SHADDA in m and not any(v in m for v in VOW):
            v=FATHA if '\u0670' in m else vowel_from_next()
            if v: add[i]=v
            continue
        if m: continue
        # article lam: (prefix) ا ل
        if c=='ل' and ((i>=1 and L[i-1][0]=='ا' and (i==1 or (i==2 and L[0][0] in PFX))) or (i==1 and L[0][0]=='ل' and KASRA in L[0][1])):
            if nx and (SHADDA in nx[1] or nx[0] in SUN): continue          # sun letter: lam is silent
            add[i]=SUKUN; continue
        if c in 'وي':
            v=vowel_from_next()
            prev=L[i-1][1] if i else ''
            if v==FATHA and not (c=='و' and i==n-2 and L[i+1][0]=='ا'):
                add[i]=v; continue
            if i>0 and ((c=='و' and DAMMA in prev) or (c=='ي' and KASRA in prev) or (not prev and not v)):
                long_[i]=True; continue
            if v: add[i]=v; continue
            if i>0 and FATHA in prev and (i==n-1 or nx and not nx[1]==''):  # diphthong ay/aw
                add[i]=SUKUN; continue
            long_[i]=True; continue
        v=vowel_from_next()
        if v: add[i]=v
    return ''.join(c+m+a for (c,m),a in zip(L,add))
def full_vowels(s):
    return re.sub('[\u0621-\u065f\u0670]+', lambda m: fix_word(m.group(0)), s)
