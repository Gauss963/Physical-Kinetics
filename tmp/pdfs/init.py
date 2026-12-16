from pathlib import Path
import re
src=Path('../Electrodynamics of Continuous')
s=(src/'main.tex').read_text()
s=s.replace('Landau & Lifshitz, Course of Theoretical Physics, Vol. 8','Lifshitz & Pitaevskii, Course of Theoretical Physics, Vol. 10').replace('ELECTRODYNAMICS OF CONTINUOUS MEDIA (Second edition)','PHYSICAL KINETICS (First edition)').replace('ELECTRODYNAMICS OF CONTINUOUS MEDIA','PHYSICAL KINETICS').replace('Electrodynamics of Continuous Media, Second Edition','Physical Kinetics, Volume 10').replace('L. D. Landau and E. M. Lifshitz, revised by ','').replace(r'L.\,D.~LANDAU \and E.\,M.~LIFSHITZ',r'E.\,M.~LIFSHITZ \and L.\,P.~PITAEVSKII')
s=s[:s.index(r'\newcommand{\ExtE}')]+r'''\newcommand{\dG}{\dd\Gamma}
\newcommand{\dP}{\dd^3p}
\newcommand{\dK}{\dd^3k}
\newcommand{\pvec}{\mathbf{p}}
\newcommand{\vvec}{\mathbf{v}}
\newcommand{\kvec}{\mathbf{k}}
\newcommand{\rvec}{\mathbf{r}}
\newcommand{\vol}{\mathscr{V}}
\newcommand{\Ham}{\mathscr{H}}
\newcommand{\coll}{\mathit C}
'''+s[s.index(r'\usepackage{enumitem}'):]
s=s[:s.index(r'\input{chapter13}')]+r'''\backmatter
\input{index}
\end{document}
'''
s=s.replace('Helpers used by Pandoc-generated chapter fragments.', 'List and image helpers.').replace(r'\input{publication}',r'''\input{publication}''')
Path('main.tex').write_text(s)
Path('tools/chapter.py').write_text((src/'tools/chapter.py').read_text().replace('range(1, 17)','range(1, 13)'))
c=Path('cover/Physical-Kinetics.tex').read_text().split(r'\input{cover-layout}')[0]
l=Path('cover/cover-layout.tex').read_text()
s=r'''% Integrated from the two original cover sources in cover/.
\thispagestyle{empty}
\begingroup
'''+c[c.index(r'\def\coColors'):] + r'''\newfontfamily\hbfont{texgyreheros}[Extension=.otf,UprightFont=*-bold]
\newfontfamily\hrfont{texgyreheros}[Extension=.otf,UprightFont=*-regular]
'''+l[l.index('\n'+r'\coColors')+1:l.index(r'\begin{document}')]+r'''\noindent\begin{tikzpicture}[remember picture,overlay]
\begin{scope}[shift={(current page.north west)},x=\pxx,y=-\pxy]
'''+l[l.index('  '+r'\useasboundingbox'):l.index(r'\end{tikzpicture}')]+r'''\end{scope}
\end{tikzpicture}
\endgroup
'''
Path('cover.tex').write_text(s)
