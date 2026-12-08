# NOTE: (1) to add stuff modify publications.bib, or this file.

from pybtex.database.input import bibtex
            #    <p >
            #         Hi! I am a Ph.D. Student in the Computer Science Department at the < a href = "https://www.technion.ac.il/" target = "_blank" > Technion < /a > under the joint supervision of < a href = "haggaim.github.io/" target = "_blank" > Haggai Maron < /a > and < a href = "https://csaws.cs.technion.ac.il/~rani/" target = "_blank" > Ran El-Yaniv < /a > . My research interests include the application of deep learning techniques to mathematical objects characterized by inherent symmetry structures, with a focus on Graph Neural networks. Additionally, I am focused on estimating uncertainty within these deep learning models.
            #     </p >
            #     <p >
            #         Previously (Summer 2022), I was a Research Scientist Intern at < a href ="https://verily.com/" target="_blank">Google-Verily</a> working with <a href="https://elad.cs.technion.ac.il/" target="_blank">Michael Elad</a> on video analysis.
            #     </p >
            #     <p >
            #     <a href = "mailto:guybs99@gmail.com" style = "margin-right: 5px" > <i class = "far fa-envelope-open fa-lg" > </i > Mail < /a >
            #     <a href = "https://scholar.google.com/citations?user=9Zvzm5MAAAAJ&hl=iw&oi=ao" target = "_blank" style = "margin-right: 5px" > <i class = "fa-solid fa-book" > </i > Scholar < /a >
            #      <a href = "https://https://github.com/BarSGuy" target = "_blank" style = "margin-right: 5px" > <i class = "fab fa-github fa-lg" > </i > Github < /a >
            #     </p >
def get_personal_data():
    name = ["Guy", "Bar-Shalom"]
    email = "guybs99@gmail.com"
    # twitter = "Mi_Niemeyer"
    # github = "m-niemeyer"
    # linkedin = "michael-niemeyer"
    bio_text = f"""
                <p>
                    Hi! I am an Empire AI Postdoctoral Fellow in the Computer Science Department at <a href="https://www.cornell.edu/" target="_blank">Cornell University</a>, hosted by <a href="https://yoavartzi.com/" target="_blank">Yoav Artzi</a>. I completed my Ph.D. in the Computer Science Department at the <a href="https://www.technion.ac.il/" target="_blank">Technion</a> under the joint supervision of <a href="https://haggaim.github.io/" target="_blank">Haggai Maron</a> and <a href="https://csaws.cs.technion.ac.il/~rani/" target="_blank">Ran El-Yaniv</a>. My research aims to make LLMs safer by detecting their misbehaviors, such as hallucinations, using structure-aware deep learning models that learn directly from their internals. I am also interested in weight-space learning, where neural networks process other neural networks. I have also worked on Geometric Deep Learning, leveraging data symmetries to build better models, with applications to Graph Neural Networks.
                </p>
                <p>Previously (Summer 2022), I was a research scientist intern at <a href ="https://verily.com/" target="_blank">Google-Verily</a> working with <a href="https://elad.cs.technion.ac.il/" target="_blank">Michael Elad</a> on video analysis. In the summer of 2025, I was a research scientist intern at <a href="https://www.meta.com/" target="_blank">Meta</a> working with <a href="https://scholar.google.com/citations?user=iiXF7KkAAAAJ&hl=en" target="_blank">Ido Guy</a>.</p>
                <p>
                    <a href="mailto:guybs99@gmail.com" style="margin-right: 5px"><i class="far fa-envelope-open fa-lg"></i> Mail</a>
                    <a href="https://scholar.google.com/citations?user=9Zvzm5MAAAAJ&hl=iw&oi=ao" target="_blank" style="margin-right: 5px"><i class="fa-solid fa-book"></i> Scholar</a>
                    <a href="https://github.com/BarSGuy" target="_blank" style="margin-right: 5px"><i class="fab fa-github fa-lg"></i> Github</a>
                    <a href="https://x.com/GuyBarSh" target="_blank" style="margin-right: 5px"><i class="fab fa-twitter fa-lg"></i> Twitter</a>
                    <a href="https://www.linkedin.com/in/guy-bar-shalom-a4b925130" target="_blank" style="margin-right: 5px"><i class="fab fa-linkedin fa-lg"></i> LinkedIn</a>
                    <a href="assets/pdf/CV.pdf" target="_blank" style="margin-right: 5px"><i class="fa fa-address-card fa-lg"></i> CV (updated Aug. 2026)</a>
                </p> 
    """
    footer = """
            <div class="col-sm-12" style="">
                <p>
                    Based on <a href="https://m-niemeyer.github.io/" target="_blank">Michael Niemeyer</a>'s website template.
                </p>
            </div>
    """
    return name, bio_text, footer

def get_news_list():
    # Newest first. Each item is (date, html_text), e.g.
    # ('Oct 2026', 'New blog post: <a href="..." target="_blank">Title</a>'),
    return [
        ('2026', '<a href="https://www.technion.ac.il/en/blog/article/technion-researchers-develop-an-innovative-approach-for-identifying-limitations-and-hallucinations-in-artificial-intelligence-models/" target="_blank">Technion article on our work on monitoring LLMs for misbehaviors</a>.'),
        ('2026', 'Awarded the PBC Postdoctoral Fellowship in Artificial Intelligence and Data Science.'),
        ('2026', 'Awarded the Empire AI Postdoctoral Fellowship, Cornell University.'),
        ('2026', 'Awarded the Viterbi Postdoctoral Fellowship for Nurturing Future Faculty Members.'),
        ('2026', 'Check out our new blog post, <a href="https://ffabffrasca.substack.com/p/detecting-llm-misbehaviors-from-the" target="_blank">Detecting LLM Misbehaviors from the Inside Out with Deep Learning on Structured Data</a>.'),
        ('2026', 'Received the KLA Research Excellence Award, Faculty of Computer Science, Technion.'),
    ]

def get_author_dict():
    return {
        'Andreas Geiger': 'https://www.cvlibs.net/',
        'Songyou Peng': 'https://pengsongyou.github.io/',
        'Zehao Yu': 'https://niujinshuchong.github.io/',
        'Torsten Sattler': 'https://tsattler.github.io/',
        'Katja Schwarz': 'https://katjaschwarz.github.io/',
        'Axel Sauer': 'https://axelsauer.com/',
        'Jonathan Barron': 'https://jonbarron.info/',
        'Ben Mildenhall': 'https://bmild.github.io/',
        'Mehdi Sajjadi': 'https://msajjadi.com/',
        'Noha Radwan': 'http://www2.informatik.uni-freiburg.de/~radwann/',
        'Chiyu Jiang': 'https://www.maxjiang.ml/',
        'Yiyi Liao': 'https://yiyiliao.github.io/',
        'Marc Pollefeys': 'https://people.inf.ethz.ch/pomarc/',
        'Michael Oechsle': 'https://moechsle.github.io/',
        'Christian Reiser': 'https://creiser.github.io/',
        'Lars Mescheder': 'https://scholar.google.de/citations?user=h2k1gL4AAAAJ&hl=de',
        'Thilo Strauss': 'https://scholar.google.com/citations?user=VlymtLQAAAAJ&hl=en',
        'Sebastian Nowozin': 'http://www.nowozin.net/sebastian/',
        'Marie-Julie Rakotosaona': 'http://www.lix.polytechnique.fr/Labo/Marie-Julie.RAKOTOSAONA/',
        'Fabian Manhardt': 'https://campar.in.tum.de/Main/FabianManhardt',
        'Diego Martin Arroyo': 'https://martinarroyo.net/',
        'Abhijit Kundu': 'https://abhijitkundu.info/',
        'Federico Tombari': 'https://www.cs.cit.tum.de/camp/members/senior-research-scientists/federico-tombari/',
        'Anpei Chen': 'https://apchenstu.github.io/',
        'Bozidar Antic': 'https://bozidarantic.com/',
        'Apratim Bhattacharyya': 'https://apratimbhattacharyya18.github.io/',
        'Siyu Tang': 'https://inf.ethz.ch/people/person-detail.MjYyNzgw.TGlzdC8zMDQsLTg3NDc3NjI0MQ==.html',
        'Hidenobu Matsuki': 'https://dblp.org/pid/225/4487.html',
        'Keisuke Tateno': 'https://campar.in.tum.de/Main/KeisukeTateno',
        'Alessio Tonioni': 'https://alessiotonioni.github.io/',
        'Christina Tsalicoglou': 'https://scholar.google.ch/citations?user=7D10QQkAAAAJ&hl=en', 
        'Amit Raj': 'https://amitraj93.github.io/',
        'Srinivas Kaza': 'https://www.linkedin.com/in/srinivas-kaza-64223b74',
        'Ben Poole': 'https://poolio.github.io/',
        'Nataniel Ruiz': 'https://natanielruiz.github.io/',
        'Shiran Zada': 'https://scholar.google.com/citations?user=I2qheksAAAAJ',
        'Kfir Aberman': 'https://kfiraberman.github.io/',
        'Michael Rubinstein': 'http://people.csail.mit.edu/mrub/',
        'Yuanzhen Li': 'http://people.csail.mit.edu/yzli/',
        'Varun Jampani': 'https://varunjampani.github.io/',
        'Francis Engelmann': 'https://francisengelmann.github.io/',
        'Mohamad Shahbazi': 'https://mohamad-shahbazi.github.io/',
        'Liesbeth Claessens': 'https://asl.ethz.ch/the-lab/people/person-detail.MjY5NDUz.TGlzdC8xNTg0LDEyMDExMzk5Mjg=.html',
        'Edo Collins': 'https://www.linkedin.com/in/edo-collins/?originalSubdomain=ch',
        'Luc Van Gool': 'https://ee.ethz.ch/the-department/faculty/professors/person-detail.OTAyMzM=.TGlzdC80MTEsMTA1ODA0MjU5.html',
        'Fangjinhua Wang': 'https://fangjinhuawang.github.io/',
        'Richard Szeliski': 'https://szeliski.org/',
        'Kunyi Li': 'https://campus.tum.de/tumonline/ee/ui/ca2/app/desktop/#/pl/ui/$ctx/visitenkarte.show_vcard?$ctx=design=ca2;header=max;lang=de&pPersonenGruppe=3&pPersonenId=6EC78DAA25310FF2',
        'Nassir Navab': 'https://www.professoren.tum.de/en/navab-nassir',
        'Rama Gosula': 'https://arvr.google.com/',
        'John Bates': 'https://arvr.google.com/',
        'Dominik Kaeser': 'https://scholar.google.com/citations?user=DQ4838YAAAAJ&hl=en',
        }

def generate_person_html(persons, connection=", ", make_bold=True, make_bold_name='Guy Bar-Shalom', add_links=True):
    links = get_author_dict() if add_links else {}
    s = ""
    for p in persons:
        string_part_i = ""
        for name_part_i in p.get_part('first') + p.get_part('last'): 
            if string_part_i != "":
                string_part_i += " "
            string_part_i += name_part_i
        if string_part_i in links.keys():
            string_part_i = f'<a href="{links[string_part_i]}" target="_blank">{string_part_i}</a>'
        if make_bold and string_part_i == make_bold_name:
            string_part_i = f'<span style="font-weight: bold";>{make_bold_name}</span>'
        if make_bold and string_part_i == (make_bold_name+str('*')):
            string_part_i = f'<span style="font-weight: bold";>{make_bold_name+str("*")}</span>'
        if p != persons[-1]:
            string_part_i += connection
        s += string_part_i
    return s

def get_paper_entry(entry_key, entry):
    s = """<div style="margin-bottom: 3em;"> <div class="row"><div class="col-sm-3">"""
    s += f"""<img src="{entry.fields['img']}" class="img-fluid img-thumbnail" alt="Project image">"""
    s += """</div><div class="col-sm-9">"""

    if 'award' in entry.fields.keys():
        s += f"""<a href="{entry.fields['html']}" target="_blank">{entry.fields['title']}</a> <span style="color: red;">({entry.fields['award']})</span><br>"""
    else:
        s += f"""<a href="{entry.fields['html']}" target="_blank">{entry.fields['title']}</a> <br>"""

    s += f"""{generate_person_html(entry.persons['author'])} <br>"""
    s += f"""<span style="font-style: italic;">{entry.fields['booktitle']}</span>, {entry.fields['year']} <br>"""

    

    # artefacts = {'html': 'Project Page', 'pdf': 'Paper', 'supp': 'Supplemental', 'video': 'Video', 'poster': 'Poster', 'code': 'Code'}
    artefacts = {'project_page': 'Project Page', 'pdf': 'Paper', 'supp': 'Supplemental',
                 'video': 'Video', 'poster': 'Poster', 'code': 'Code', 'poster': 'Poster', 'short_talk': 'Short talk', 'slides': 'Slides', 'errata': 'Errata'}
    i = 0
    for (k, v) in artefacts.items():
        if k in entry.fields.keys():
            if i > 0:
                s += ' / '
            s += f"""<a href="{entry.fields[k]}" target="_blank">{v}</a>"""
            i += 1
        else:
            print(f'[{entry_key}] Warning: Field {k} missing!')

    # cite = "<pre><code>@InProceedings{" + f"{entry_key}, \n"
    # cite += "\tauthor = {" + f"{generate_person_html(entry.persons['author'], make_bold=False, add_links=False, connection=' and ')}" + "}, \n"
    # for entr in ['title', 'booktitle', 'year']:
    #     cite += f"\t{entr} = " + "{" + f"{entry.fields[entr]}" + "}, \n"
    # cite += """}</pre></code>"""
    # s += " /" + f"""<button class="btn btn-link" type="button" data-toggle="collapse" data-target="#collapse{entry_key}" aria-expanded="false" aria-controls="collapseExample" style="margin-left: -6px; margin-top: -2px;">Expand bibtex</button><div class="collapse" id="collapse{entry_key}"><div class="card card-body">{cite}</div></div>"""
    s += """ </div> </div> </div>"""
    return s

def get_talk_entry(entry_key, entry):
    s = """<div style="margin-bottom: 3em;"> <div class="row"><div class="col-sm-3">"""
    s += f"""<img src="{entry.fields['img']}" class="img-fluid img-thumbnail" alt="Project image">"""
    s += """</div><div class="col-sm-9">"""
    s += f"""{entry.fields['title']}<br>"""
    s += f"""<span style="font-style: italic;">{entry.fields['booktitle']}</span>, {entry.fields['year']} <br>"""

    artefacts = {'slides': 'Slides', 'video': 'Recording'}
    i = 0
    for (k, v) in artefacts.items():
        if k in entry.fields.keys():
            if i > 0:
                s += ' / '
            s += f"""<a href="{entry.fields[k]}" target="_blank">{v}</a>"""
            i += 1
        else:
            print(f'[{entry_key}] Warning: Field {k} missing!')
    s += """ </div> </div> </div>"""
    return s

def get_publications_html():
    parser = bibtex.Parser()
    bib_data = parser.parse_file('publication_list.bib')
    keys = bib_data.entries.keys()
    s = ""
    for k in keys:
        s+= get_paper_entry(k, bib_data.entries[k])
    return s

def get_talks_html():
    parser = bibtex.Parser()
    bib_data = parser.parse_file('talk_list.bib')
    keys = bib_data.entries.keys()
    s = ""
    for k in keys:
        s+= get_talk_entry(k, bib_data.entries[k])
    return s

def get_news_item(date, text):
    return f"""<li style="margin-bottom: 0.4em;"><span style="font-weight: bold; display: inline-block; min-width: 6.5em;">{date}</span> {text}</li>"""

def get_news_html(num_visible=5):
    news = get_news_list()
    if not news:
        return """<p style="color: gray; font-style: italic;">No news yet.</p>"""
    s = """<ul class="list-unstyled">"""
    s += "".join(get_news_item(d, t) for (d, t) in news[:num_visible])
    s += """</ul>"""
    if len(news) > num_visible:
        s += """<div class="collapse" id="collapseNews"><ul class="list-unstyled">"""
        s += "".join(get_news_item(d, t) for (d, t) in news[num_visible:])
        s += """</ul></div>"""
        s += """<button class="btn btn-link" type="button" data-toggle="collapse" data-target="#collapseNews" aria-expanded="false" aria-controls="collapseNews" style="padding: 0;">Show older news</button>"""
    return s

def get_index_html():
    news = get_news_html()
    pub = get_publications_html()
    talks = get_talks_html()
    name, bio_text, footer = get_personal_data()
    s = f"""
    <!doctype html>
<html lang="en">

<head>
  <!-- Required meta tags -->
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no">

  <!-- Bootstrap CSS -->
  <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/4.0.0/css/bootstrap.min.css"
    integrity="sha384-Gn5384xqQ1aoWXA+058RXPxPg6fy4IWvTNh0E263XmFcJlSAwiGgFAW/dAiS6JXm" crossorigin="anonymous">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.2.0/css/all.min.css" integrity="sha512-xh6O/CkQoPOWDdYTDqeRdPCVd1SpvCA9XXcUnZS2FmJNp1coAFzvtCN9BmamE+4aHK8yyUHUSCcJHgXloTyT2A==" crossorigin="anonymous" referrerpolicy="no-referrer" />

  <title>{name[0] + ' ' + name[1]}</title>
  <link rel="icon" type="image/x-icon" href="assets/favicon.ico">
</head>

<body>
    <div class="container">
        <div class="row">
            <div class="col-md-1"></div>
            <div class="col-md-10">
                <div class="row" style="margin-top: 3em;">
                    <div class="col-sm-12" style="margin-bottom: 1em;">
                    <h3 class="display-4" style="text-align: center;"><span style="font-weight: bold;">{name[0]}</span> {name[1]}</h3>
                    </div>
                    <br>
                    <div class="col-md-10" style="">
                        {bio_text}
                    </div>
                    <div class="col-md-2" style="">
                        <img src="assets/img/profile.jpg" class="img-thumbnail" width="280px" alt="Profile picture">
                    </div>
                </div>
                <div class="row" style="margin-top: 1em;">
                    <div class="col-sm-12" style="">
                        <h4>News</h4>
                        {news}
                    </div>
                </div>
                <div class="row" style="margin-top: 1em;">
                    <div class="col-sm-12" style="">
                        <h4>Selected Publications</h4>
                        <p> * indicates equal contribution</p>
                        {pub}
                    </div>
                </div>
                <div class="row" style="margin-top: 3em; margin-bottom: 1em;">
                    {footer}
                </div>
            </div>
            <div class="col-md-1"></div>
        </div?
    </div>

    <!-- Optional JavaScript -->
    <!-- jQuery first, then Popper.js, then Bootstrap JS -->
    <script src="https://code.jquery.com/jquery-3.2.1.slim.min.js"
      integrity="sha384-KJ3o2DKtIkvYIK3UENzmM7KCkRr/rE9/Qpg6aAZGJwFDMVNA/GpGFF93hXpG5KkN"
      crossorigin="anonymous"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/popper.js/1.12.9/umd/popper.min.js"
      integrity="sha384-ApNbgh9B+Y1QKtv3Rn7W3mgPxhU9K/ScQsAP7hUibX39j7fakFPskvXusvfa0b4Q"
      crossorigin="anonymous"></script>
    <script src="https://maxcdn.bootstrapcdn.com/bootstrap/4.0.0/js/bootstrap.min.js"
      integrity="sha384-JZR6Spejh4U02d8jOt6vLEHfe/JQGiRRSQQxSfFWpi1MquVdAyjUar5+76PVCmYl"
      crossorigin="anonymous"></script>
</body>

</html>
    """
    return s


def write_index_html(filename='index.html'):
    s = get_index_html()
    with open(filename, 'w') as f:
        f.write(s)
    print(f'Written index content to {filename}.')

if __name__ == '__main__':
    write_index_html('index.html')