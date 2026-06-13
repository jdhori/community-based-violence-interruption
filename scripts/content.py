# -*- coding: utf-8 -*-
"""Single source of truth for the accessible edition of:

  "Community-Based Violence Interruption & Public Safety"
  Shani Buggs, Ph.D. (University of California, Davis), July 2022
  Part of an Arnold Ventures series on the justice system and public safety.

Faithful transcription of the original 14-page PDF. All deliverables
(Markdown, HTML, PDF/UA-1) are generated from the data below so the three
formats never drift. Do NOT hand-edit the generated files in document/.

Inline conventions inside paragraph strings:
  {4,5}        -> a group of in-text endnote citations (rendered as superscript
                  links to the matching endnotes; each number is its own link).
  **text**     -> bold run, faithful to the bold emphasis in the source.

Endnote text is stored verbatim. Where an endnote ends in a bare http(s) URL,
the generators relocate that URL onto the cited work's title (see ENDNOTE_LINKS)
instead of printing the raw web address. This yields descriptive link text
(WCAG 2.4.4 Link Purpose) rather than a screen-reader-hostile URL string; the
underlying source link is preserved as the anchor's href.
"""

META = {
    "title": "Community-Based Violence Interruption & Public Safety",
    "author": "Shani Buggs, Ph.D.",
    "affiliation": "University of California, Davis",
    "date": "July 2022",
    "publisher": "Arnold Ventures",
    "series_note_pre": "This article is part of a series of papers that Arnold Ventures "
    "commissioned exploring the relationship between the justice system and public "
    "safety. Find the rest of the series at ",
    "series_link_text": "ArnoldVentures.org/PublicSafetySeries",
    "series_link_href": "https://ArnoldVentures.org/PublicSafetySeries",
    "lang": "en",
    "description": "An accessible (WCAG 2.1 AA) digital edition of Shani Buggs's "
    "July 2022 Arnold Ventures essay arguing for community-based violence "
    "intervention (CVI) as an integral element of public safety.",
    "keywords": "community-based violence intervention, CVI, public safety, "
    "gun violence prevention, violence interruption, Arnold Ventures, Shani Buggs",
}

# Each section: level (2 or 3), id slug, heading, list of paragraph strings.
SECTIONS = [
    {
        "level": 2,
        "id": "introduction",
        "heading": "Introduction",
        "paras": [
            "This essay argues for increased recognition and support of community-based "
            "violence intervention (CVI) as an integral element of public safety strategies "
            "to reduce community violence. While the work of CVI has long been important to "
            "the communities in which they were created, the unprecedented rise in gun "
            "violence since 2020, coupled with growing recognition from community members, "
            "elected officials and law enforcement that violence reduction strategies rooted "
            "in community are necessary for community safety, make this work more vital than "
            "ever. Achieving sustained reductions in violence will require not just the "
            "incorporation of CVI into public safety plans, but also the intentional "
            "investment in an ecosystem of human capital development and community stability "
            "for the people and neighborhoods most impacted by violence.",
        ],
    },
    {
        "level": 2,
        "id": "background",
        "heading": "Background",
        "paras": [
            "Community violence, defined as deliberate acts of physical harm that occur "
            "among non-intimately related persons,{1} has surged in the United States since "
            "the onset of the COVID-19 pandemic. In 2020, the United States experienced the "
            "largest one-year increase in homicides on record \u2013 about a 30% increase "
            "compared to 2019 \u2013 and 2021 and 2022 estimates project continued elevated "
            "homicide rates.{2} This tragic trend has been largely driven by increases in "
            "gun-related violence. The percentage of violence using guns has been steadily "
            "increasing over the past decade, yet it swelled in 2020.{3} While there is very "
            "limited data available to assess a causal relationship between the increased gun "
            "violence and gun purchasing, which has also increased to record levels since the "
            "beginning of the pandemic,{4,5} prior research,{6} as well as reports from "
            "community members and law enforcement officials,{7} suggest that the sheer "
            "number of guns in communities may be one of myriad factors contributing to the "
            "rise in guns violence.{8} And while the rise in violence has been felt in cities "
            "large and small, and regardless of the political affiliation or ideologies of "
            "local or state leaders, it has not been distributed evenly within those cities.",
            "Research has shown that the same communities that already had higher-than-average "
            "rates of violence are the very ones that have borne the brunt of the heartbreaking "
            "rise in homicides and shootings since early 2020.{9,10} The neighborhoods most "
            "wrought with violence are among the most racially and economically segregated in "
            "their cities, illustrating the salience of research showing that structural "
            "disadvantage due to racist and capitalistic policies and practices across "
            "institutions has led to inequitable access to power, health, and opportunity, "
            "particularly for minoritized communities, thereby creating the conditions in which "
            "community violence flourishes.{11,12,13,14,15} These neighborhoods have plenty of "
            "community-level risk factors that raise the likelihood of elevated levels of "
            "violence: high income inequality,{16} residential and economic "
            "segregation,{14,15,17,18} and environmental pollution,{19,20,21} concentrations of "
            "individuals and families with housing and economic instability, criminal-legal and "
            "incarceration histories, chronic disease, substance use disorders, and low rates of "
            "educational attainment; and elevated percentages of vacant buildings and "
            "lots.{22,23,24,25} They also have few protective factors that can buffer the "
            "effects of violence exposure, such as access to quality educational and youth "
            "development experiences, living wage economic opportunities, stable housing, and "
            "affordable healthcare. Consequently, due to historical and contemporary structural "
            "racism and concentrated disadvantage, Black and Latino/a/x children, young adults, "
            "and families are disproportionately exposed to devastating rates of violent injury "
            "and death. Yet it is critically important to understand that this is not a new "
            "phenomenon: Black male children and adults aged 15-34 have been dying of gun "
            "homicide at a rate that is at least seventeen times that of the overall U.S. "
            "population, while gun homicide has been the second leading cause of death for "
            "Latinx male children and adults aged 15-34, for well over 20 years.{26} These "
            "inequitable community conditions have persisted for decades, and these disparities "
            "in violence have only grown worse since the pandemic, with the homicide rate for "
            "Black boys and young men increasing by nearly 40% in 2020.{27}",
            "As local, state, and federal policymakers and law enforcement officials struggle "
            "to contain the violence plaguing predominantly low-income, Black and brown "
            "communities, there has been increasing acknowledgement that relying on arrests, "
            "surveillance, occupation, and punitive measures alone will not achieve "
            "improvements in public safety.{28,29,30} Thus, alternative approaches to violence "
            "intervention and prevention, particularly those rooted in community, are gaining "
            "traction. Though community-based violence intervention (CVI) programs have existed "
            "for years, there is growing recognition of the value they can bring to communities, "
            "by not only identifying, reaching, and intervening in escalating and potentially "
            "lethal situations prior to violence occurring, but also changing the life courses "
            "of individuals at risk of either perpetrating or becoming victims of violence. As "
            "illustrated below, CVI incorporates peer support, harm reduction, and resource "
            "offerings to help meet the immediate and longer-term needs of those individuals at "
            "the highest risk of violence involvement. This person-focused approach, when "
            "properly invested in and implemented, has promising potential to slow the rates of "
            "violence in neighborhoods besieged by it. I argue that, for cities and counties "
            "around the U.S. to see meaningful and sustained reductions in community violence, "
            "community-based violence intervention must be viewed as an essential element of "
            "community safety and integrated into city or county public safety plans. I also "
            "argue that, for CVI to be most successful, there must be intentional investment in "
            "the human capital and economic needs of those served by CVI programs to create an "
            "ecosystem of support for community safety and health for communities most impacted "
            "by violence.",
        ],
    },
    {
        "level": 2,
        "id": "cvi-person-centered-engagement",
        "heading": "Community-Based Violence Intervention and the Significance of "
        "Person-Centered Engagement",
        "paras": [
            "Community-based violence intervention (CVI) is an approach that recognizes that "
            "the persistence of violence in many low-income Black and brown communities in the "
            "U.S. requires tactics for immediately reducing violence while also attempting to "
            "alleviate the structural and social harms of the environments in which it thrives. "
            "CVI programs operate in communities that have higher-than-average rates of "
            "violence; they are implemented precisely because violence is stubbornly high in "
            "specific neighborhoods or among certain residents. Both academic research and "
            "experiential knowledge from law enforcement and community members have found that "
            "an outsized proportion of the violence in any community is driven by a small number "
            "of individuals, even within neighborhoods with high rates of violence.{31,32,33} "
            "Though community-based violence reduction efforts \u2013 particularly those that "
            "prioritize social and behavioral interventions \u2013 have proliferated since the "
            "1990s,{34,35} with dozens in existence today, the concept of using focused and "
            "person-centered harm mitigation strategies to reduce poor health outcomes predates "
            "the past 30 years. Disenfranchised populations have long incorporated their own "
            "community-centered outreach strategies to progress individual and community "
            "well-being and reduce mortality and morbidity. Whether formally or informally "
            "considered community health or peer support workers, community-based outreach "
            "workers have been utilized for health-related improvement related to issues such "
            "as teen pregnancy, substance use disorder, HIV and AIDS, mental health service "
            "utilization, or community empowerment.{36,37,38,39,40,41,42,43,44} Similarly, "
            "outreach activities to address unmet needs for those most vulnerable to violence "
            "and other negative health outcomes, including those led by Black churches and "
            "community-based organizations, have been in practice for "
            "decades.{45,46,47,48,49,50} These strategies operate with the understanding that "
            "individuals who exist at the margins of their communities and are at high risk for "
            "poor health outcomes are also often chronically alienated by, disconnected from, "
            "and distrustful of traditional structures of support, safety, and health.{51,52} "
            "The efforts also recognize how valuable \u201ccredible messengers\u201d are for "
            "reaching marginalized individuals \u2013 they appreciate that consistent, prosocial "
            "support from people who are deemed relatable and credible to their intended "
            "audience and who establish authentic, trustful, and caring relationships is an "
            "important first step to promoting lifestyle or behavior change. Thus, CVI leverages "
            "the power of relationships to not only engage and build genuine connections with "
            "individuals at high risk of violence involvement, but to also create pathways for "
            "identifying and addressing the needs of those individuals, alter unhealthy or "
            "negative life trajectories, and facilitate immediate and longer-term desistance "
            "from violence.",
            "Being at high risk of violence involvement means that one is at risk of being "
            "either a victim or perpetrator of violence, given overlap between these populations "
            "due to social and geographic proximity or similarities in lifestyles.{53} "
            "Therefore, CVI programs may engage clients in the community \u2013 on street "
            "corners, porch stoops, parks, alleys, outside of schools or workplaces \u2013 or "
            "directly at the bedside in emergency departments or trauma service units following "
            "violent injury. Engagement is also not limited to normal weekday work hours; "
            "workers may respond to or meet their clients on weekends and at all times of the "
            "night, demonstrating a commitment to being a consistent and reliable "
            "presence.{54,55} These credible, dependable, and persistent CVI staff facilitate "
            "the establishment of genuine relationships and formal or informal social support, "
            "which has been well documented as a protective factor for violence "
            "involvement{56,57,58,59} and can open the door to conversations and activities that "
            "may eventually foster growth and transformation. CVI professionals aim to expose "
            "their audience to new ideas and ways of thinking and living through discussions and "
            "exposure to opportunities. The staff connect individuals to programs, resources, "
            "and trainings that can help to address personal and familial needs and encourage "
            "personal and professional development. Importantly, CVI programs appreciate that "
            "successful and sustained change may require the support of family, neighbors, and "
            "community supports, so in addition to their individual-level relationships, they "
            "also collaborate with residents, support services, and other community-based "
            "organizations on community development and empowerment projects. Through this wider "
            "range of influence, CVI programs have the ability to help shift community norms "
            "around violence \u2013 both its use to resolve conflict and how we choose to respond "
            "to those who have engaged in it \u2013 and to promote messages of nonviolence, "
            "collaboration, and the importance of continuing to support and uplift even those "
            "who may have previously engaged in violence or other behavior harmful to the "
            "community.{60,61,62}",
        ],
    },
    {
        "level": 2,
        "id": "cvi-strategies",
        "heading": "Community-Based Violence Intervention Strategies",
        "paras": [
            "While forming authentic, nurturing relationships with individuals at high risk of "
            "violence involvement is a necessary starting point for CVI programs, additional "
            "other elements of support must be offered to maintain connections and help address "
            "the needs of those engaged by the programs. CVI programs can vary widely in terms "
            "of their theoretical frameworks for violence prevention, program models and "
            "objectives, and implementation tactics. However, many programs, including those "
            "that have been externally evaluated, integrate one or more of the following broad "
            "categories of support. Some programs, like Advance Peace, offer **formal "
            "mentorship** to clients, working with individuals to identify and then meet "
            "personal goals that can increase self-efficacy and stability, and rewarding their "
            "engagement and progress with small stipends and **transformational travel or "
            "outings** as positive reinforcement and encouragement.{63,64} Hospital-based or "
            "hospital-linked violence intervention programs,{65} as well as programs like "
            "United Teen Equality Center,{66} or initiatives such as those led by the City of "
            "Oakland\u2019s Department of Violence Prevention,{67} include **case management** "
            "and **wraparound services**, helping to facilitate processes such as applying for "
            "jobs, obtaining licenses or social security cards, or linking participants with "
            "services that can address economic, educational, health, or social needs of the "
            "participants or their families. Models such as the Institute for Nonviolence{68} "
            "and Cure Violence{69} have outreach staff specifically trained in **conflict "
            "mediation** and **violence interruption**, working to identify, de-escalate, and "
            "resolve potentially dangerous conflicts while also teaching individuals how to "
            "resolve conflict and situations that elicit negative affect without resorting to "
            "lethal violence. Other models, such as READI Chicago,{70} Chicago CRED,{71} and "
            "Roca,{72} prioritize **cognitive behavioral interventions** and **job training** to "
            "address their clients\u2019 coping with prior traumas and help shape responses to "
            "future incidents that could trigger harmful thoughts and actions while also "
            "preparing them for stable employment and career opportunities. Another element of "
            "support is **incident response** and **victim services**, like Youth ALIVE\u2019s "
            "Khadafy Washington Project{73} and LIFE Camp Inc.,{74} where CVI workers respond to "
            "the scenes of violent incidents to not only help quell potential retaliation, but "
            "to also offer connection to grief services, assist with navigation of criminal "
            "legal processes, or coordinate community vigils. Conflict mediation/interruption "
            "and incident responses in particular are important for curbing surges in violence "
            "without relying on increased police presence or arrests, as explained through the "
            "trainings of outreach workers and interventionists by the Urban Peace "
            "Institute.{75} Many CVI programs, including some of those listed, integrate more "
            "than one of these broad categories of support, depending on their program models "
            "and staffing capacities. There is also often variation in the ways models are "
            "conceived and implemented in different locales.",
        ],
    },
    {
        "level": 2,
        "id": "evaluations",
        "heading": "Evaluations of CVI Effectiveness",
        "paras": [
            "There has been limited peer-reviewed or independent evaluation of CVI\u2019s impact "
            "on violence outcomes, and the findings have been mixed. However, rather than "
            "writing off CVI as an ineffective approach to violence reduction, numerous scholars "
            "have suggested that existing evaluations have been ill positioned to demonstrate "
            "effectiveness of the approach.{76,77,78}",
            "The most studied CVI program is the Cure Violence intervention, which has been "
            "replicated in dozens of cities around the United States. The program has been found "
            "to reduce youths\u2019 willingness to turn to violence to resolve conflict, improve "
            "confidence in police, and increase confidence in the community in its collective "
            "ability to reduce gun violence.{79,80} Researchers have also found that the program "
            "increased preferences for nonviolence responses to interpersonal conflicts.{81} "
            "However, studies of Cure Violence\u2019s impact on gun violence outcomes, while "
            "generally positive, have produced varied program effect estimates across places "
            "\u2013 sometimes within the same city \u2013, with some studies reporting null or "
            "negative results.{82,83,84,85} Hospital-based violence intervention program "
            "evaluations have found that violently injured individuals who participated in those "
            "programs were often less likely to be convicted of a future crime and less likely "
            "to be subsequently violently reinjured than those who did not receive intervention "
            "services, but there have been few published program evaluations since the early "
            "2000s. The Operation Peacemaker Fellowship in Richmond, CA, from which the Advance "
            "Peace model was created, was associated with statistically significant reductions "
            "in gun violence, but the evaluators attributed a smaller yet nontrivial increase in "
            "non-gun violence to the model as well.{86} An evaluation of Advance Peace in "
            "Sacramento found that the program was associated with mean gun violence incident "
            "decreases ranging from 8% to 29% in the four communities where the program was "
            "implemented, compared with an overall 9% increase in gun violence incidents in "
            "non-Advance Peace zones, but interrupted time series analyses did not find those "
            "reductions to be statistically significant.{87} Preliminary results from a "
            "randomized control trial of the READI program have found that two-thirds of program "
            "participants were less likely to be arrested for a shooting and almost 20% less "
            "likely to be violently injured or killed when compared to community members with "
            "similar violence risk profiles, but again, the results were not statistically "
            "significant.{88}",
            "Researchers and practitioners alike have identified a number of challenges "
            "associated with identifying CVI strategies\u2019 effectiveness at reducing "
            "community violence. Some are listed below:",
        ],
    },
    {
        "level": 3,
        "id": "methodological-challenges",
        "heading": "Methodological and Technical Challenges",
        "paras": [
            "CVI programs are usually not implemented randomly \u2013 they are designed to "
            "engage the individuals at highest risk of violence involvement in communities where "
            "violence is already high. Thus, finding appropriate comparison areas is routinely "
            "challenging. Most evaluations are conducted at the population level, examining "
            "neighborhood or city-level outcomes, while CVI programs operate primarily at the "
            "individual level, so the units of analyses in evaluation studies often do not match "
            "how the programs track progress.",
        ],
    },
    {
        "level": 3,
        "id": "operational-challenges",
        "heading": "Program Implementation and Operational Challenges",
        "paras": [
            "CVI programs have historically been, and continue to be, severely underfunded; "
            "most workers struggle with financial stability on their CVI salaries.{89} Program "
            "leaders regularly cite significant challenges to securing adequate financial and "
            "political support for the operation or evaluation, attributing much of the funding "
            "battles to reluctance to invest substantial time and resources to the population "
            "being served, despite some cost-benefit analyses showing the programs to have "
            "remarkable returns on investment.{90,91} In addition to operating on thin budgets, "
            "CVI programs are typically grant-funded for 1-2 years, and funding streams and "
            "commitments can widely fluctuate. Insufficient and inconsistent commitments, "
            "financial and otherwise, to CVI professionals\u2019 pay and benefits, safety, "
            "coping with trauma, training, support, and professional development can "
            "independently and collectively lead to uneven implementation and operation of the "
            "program models. Furthermore, programs may encounter difficulties in hiring the most "
            "appropriate staff \u2013 individuals who are credible to the population, healed from "
            "their own experiences of trauma and able to cope with the relentless trauma that "
            "comes with working in community violence intervention, and unwilling to engage in "
            "behaviors that could potentially undermine their own or the program\u2019s "
            "credibility with any stakeholders, including clients, police, and other "
            "community-based organizations.",
        ],
    },
    {
        "level": 3,
        "id": "conceptual-challenges",
        "heading": "Conceptual Challenges",
        "paras": [
            "Many of the program evaluations to-date, while rightly considering the "
            "interventions\u2019 impacts on violence, do not account for the programs\u2019 "
            "theories of change and the ways in which participants and program personnel "
            "experience or visualize progress or success. CVI programs intentionally engage "
            "individuals who are the hardest to reach and most disconnected from traditional "
            "institutions and systems of support. The intended population faces difficult and "
            "uphill battles towards lifestyle transformation, and their journeys are often "
            "nonlinear and marked by setbacks as well as successes that cannot be measured "
            "simply by looking at law enforcement or criminal legal outcomes. And finally, "
            "outreach strategies are not designed or equipped to address structural racism and "
            "other upstream determinants of health, such as early childhood supports, health "
            "care, jobs that provide living wages, affordable and stable housing, healthy "
            "nutrition, safe spaces for play, and quality education. Therefore, there must be "
            "recognition that these strategies should exist within a broader framework of a "
            "multi-systems shift towards equity and justice for all, including those of us with "
            "harmful pasts or who have been largely dismissed as unreachable.",
        ],
    },
    {
        "level": 3,
        "id": "cvi-successes",
        "heading": "Examples of CVI Successes \u2013 With Comprehensive Investment",
        "paras": [
            "New York, Oakland, and Los Angeles each achieved notable citywide reductions in "
            "community violence in the 2010s by recognizing that CVI requires a multi-sector "
            "infrastructure and ecosystem of support to be successful.{92,93,94,95,96,97} These "
            "cities have focused less on implementing one particular CVI model or program, but "
            "instead on building a comprehensive system that coordinates multiple stakeholders, "
            "relevant public agencies, service providers, and CVI interventions \u2013 including "
            "violence interruption, crisis response, case management, mentorship, behavioral "
            "therapy, and hospital-based or -linked programs \u2013 to offer a broad network of "
            "supportive services to participants and their families. The efforts in those cities "
            "engage intentionally and authentically with communities, which allows for "
            "collaborative strategic planning and meaningful feedback loops. They provide "
            "individualized wraparound services to address program participants\u2019 needs, "
            "integrating elements of life coaching, supportive healing, restorative justice, and "
            "community empowerment into program offerings. The local leaders who oversaw these "
            "reductions in violence expressed commitment to shifts from harm, suppressive law "
            "enforcement tactics and encouraged positive and productive engagement initiatives "
            "between communities and law enforcement. And, perhaps most importantly, they "
            "allocated substantial and sustained resources for their programs, the participants "
            "they engage, and the CVI professionals working tirelessly to help save lives. These "
            "localities have consistently devoted a portion of their city and county revenue "
            "streams and budgets to CVI, recognizing the need for continued funding for these "
            "strategies as well as their place within a broader community safety framework. "
            "While these cities have not been immune to the rises in gun violence experienced "
            "since 2020, and they have even worsened challenges associated with the structural "
            "determinants of community violence than they did pre-pandemic, such as income "
            "inequality, poor mental and physical health, and substance use disorders, their "
            "prior commitments to CVI should serve as a guide for doubling down on "
            "community-based violence intervention efforts, rather than retreating from them.",
        ],
    },
    {
        "level": 2,
        "id": "conclusion",
        "heading": "Conclusion",
        "paras": [
            "We have seen with the COVID-19 pandemic that those communities that have the least "
            "support and are most vulnerable to economic, health, and social inequities are "
            "those that suffer the most when we do not have stronger infrastructures of health "
            "and safety. As violence continues to devastate those communities at disturbing "
            "rates, we must urgently respond, and given what we know about the challenges and "
            "potentials of CVI, we have the opportunity to respond differently and with greater "
            "attention to supporting and uplifting individuals at high risk of violence "
            "involvement before, rather than after, violence takes place. CVI programs require "
            "consistent, patient leadership and program oversight, with the ability to nimbly "
            "respond to community needs and to adjust their program tactics and offerings to "
            "meet the needs of the individuals they serve. Importantly, to be able to follow "
            "through on commitments to help their clients, CVI strategies must have sufficient "
            "access to, support from, and collaboration with social services, community "
            "nonprofits, and city agencies that are properly trained, staffed, and willing to "
            "work with this population. By investing in community safety infrastructure, which "
            "must include not just CVI but also the community-based services and supports needed "
            "to create stability and opportunity for those most impacted by violence, and by "
            "investing in comprehensive evaluation of that infrastructure, we have the chance to "
            "help create more favorable conditions that can lead to reductions in violence and "
            "improvements in wellbeing for individuals, families, and communities most harmed by "
            "the violence we see today.",
        ],
    },
]

# Endnotes 1..97 (verbatim). A terminal bare URL is relocated onto the cited
# work's title at render time (see ENDNOTE_LINKS); the raw address is dropped
# from the visible/printed text but kept as the link target.
ENDNOTES = [
    "Cooley-Quille MR, Turner SM, Beidel DC. Emotional impact of children\u2019s exposure to community violence: a preliminary study. J Am Acad Child Adolesc Psychiatry. 1995 Oct;34(10):1362-8. doi: 10.1097/00004583-199510000-00022. PMID: 7592274",
    "Rosenfeld and Lopez. Pandemic, Social Unrest, and Crime in U.S. Cities: Year-End 2021 Update. Washington, D.C.: Council on Criminal Justice, January 2022.",
    "CDC\u2019s WISQARS\u2122 (Web-based Injury Statistics Query and Reporting System). Fatal Injury Reports, 1999-2020, for National, Regional, and State. Accessed February 2, 2022.",
    "Schleimer, Julia P., Christopher D. McCort, Aaron B. Shev, Veronica A. Pear, Elizabeth Tomsich, Alaina De Biasi, Shani Buggs, Hannah S. Laqueur, and Garen J. Wintemute. \u201cFirearm purchasing and firearm violence during the coronavirus pandemic in the United States: a cross-sectional study.\u201d Injury epidemiology 8, no. 1 (2021): 1-10.",
    "Miller, Matthew, Wilson Zhang, and Deborah Azrael. \u201cFirearm purchasing during the COVID-19 pandemic: results from the 2021 National Firearms Survey.\u201d Annals of internal medicine 175, no. 2 (2022): 219-225.",
    "Laqueur, Hannah S., Rose M. C. Kagawa, Christopher D. McCort, Rocco Pallin, and Garen Wintemute. The impact of spikes in handgun acquisitions on firearm-related harms. Inj. Epidemiol. 6, 35 (2019). https://doi.org/10.1186/s40621-019-0212-0.",
    "Barton, Champe. \u201cNew data suggests a connection between pandemic gun sales and increased violence.\u201d The Trace, December 8, 2021, https://www.thetrace.org/2021/12/atf-time-to-crime-gun-data-shooting-pandemic/.",
    "The Johns Hopkins Center for Gun Violence Solutions. \u201cA year in review: 2020 gun deaths in the U.S.\u201d April 28, 2022, https://publichealth.jhu.edu/sites/default/files/2022-05/2020-gun-deaths-in-the-us-4-28-2022-b.pdf.",
    "Casanova, Stephanie, and Annie Sweeny. \u201cViolence spike of 2020 widened familiar safety gap between city neighborhoods, University of Chicago Crime Lab analysis shows.\u201d Chicago Tribune, July 28, 2021, https://www.chicagotribune.com/news/criminal-justice/ct-2020-homicide-rate-spike-safety-gap-20210729-3lau7u2mijgaxjkvfkqqnvooee-story.html.",
    "Schleimer, Julia P., Shani A. Buggs, Christopher D. McCort, Veronica A. Pear, Alaina De Biasi, Elizabeth Tomsich, Aaron B. Shev, Hannah S. Laqueur, and Garen J. Wintemute. \u201cNeighborhood racial and economic segregation and disparities in violence during the CoViD-19 pandemic.\u201d American journal of public health 112, no. 1 (2022): 144-153.",
    "Bailey, Zinzi D., Nancy Krieger, Madina Ag\u00e9nor, Jasmine Graves, Natalia Linos, and Mary T. Bassett. \u201cStructural racism and health inequities in the USA: evidence and interventions.\u201d The lancet 389, no. 10077 (2017): 1453-1463.",
    "Houghton, August, Olan Jackson-Weaver, Eman Toraih, Nicholas Burley, Terence Byrne, Patrick McGrew, Juan Duchesne, Danielle Tatum, and Sharven Taghavi. \u201cFirearm homicide mortality is influenced by structural racism in US metropolitan areas.\u201d Journal of trauma and acute care surgery 91, no. 1 (2021): 64-71.",
    "Burrell, Marcus, Ann Marie White, Leah Frerichs, Melanie Funchess, Catherine Cerulli, Lauren DiGiovanni, and Kristen Hassmiller Lich. \u201cDepicting \u201cthe system\u201d: How structural racism and disenfranchisement in the United States can cause dynamics in community violence among males in urban Black communities.\u201d Social Science & Medicine 272 (2021): 113469.",
    "Benns, Matthew, Matthew Ruther, Nicholas Nash, Matthew Bozeman, Brian Harbrecht, and Keith Miller. \u201cThe impact of historical racism on modern gun violence: Redlining in the city of Louisville, KY.\u201d Injury 51, no. 10 (2020): 2192-2198.",
    "Jacoby, Sara F., Beidi Dong, Jessica H. Beard, Douglas J. Wiebe, and Christopher N. Morrison. \u201cThe enduring impact of historical and structural racism on urban violence in Philadelphia.\u201d Social Science & Medicine 199 (2018): 87-95.",
    "Rowhani-Rahbar, Ali, Duane Alexander Quistberg, Erin R. Morgan, Anjum Hajat, and Frederick P. Rivara. \u201cIncome inequality and firearm homicide in the US: a county-level cohort study.\u201d Injury prevention 25, no. Suppl 1 (2019): i25-i30.",
    "Browning, Christopher R., Reginald A. Byron, Catherine A. Calder, Lauren J. Krivo, Mei-Po Kwan, Jae-Yong Lee, and Ruth D. Peterson. \u201cCommercial density, residential concentration, and crime: Land use patterns and violence in neighborhood context.\u201d Journal of Research in Crime and Delinquency 47, no. 3 (2010): 329-357.",
    "Krivo, Lauren J., Reginald A. Byron, Catherine A. Calder, Ruth D. Peterson, Christopher R. Browning, Mei-Po Kwan, and Jae Yong Lee. \u201cPatterns of local segregation: Do they matter for neighborhood crime?.\u201d Social science research 54 (2015): 303-318.",
    "Bondy, Malvina, Sefi Roth, and Lutz Sager. \u201cCrime is in the air: The contemporaneous relationship between air pollution and crime.\u201d Journal of the Association of Environmental and Resource Economists 7, no. 3 (2020): 555-585.",
    "Boutwell, Brian B., Erik J. Nelson, Zhengmin Qian, Michael G. Vaughn, John P. Wright, Kevin M. Beaver, J. C. Barnes et al. \u201cAggregate-level lead exposure, gun violence, homicide, and rape.\u201d PloS one 12, no. 11 (2017): e0187953.",
    "Stretesky, Paul B., and Michael J. Lynch. \u201cThe relationship between lead exposure and homicide.\u201d Archives of pediatrics & adolescent medicine 155, no. 5 (2001): 579-582.",
    "Poulson, Michael, Miriam Y. Neufeld, Tracey Dechert, Lisa Allee, and Kelly M. Kenzik. \u201cHistoric redlining, structural racism, and firearm violence: A structural equation modeling approach.\u201d The Lancet Regional Health-Americas 3 (2021): 100052.",
    "Kim, Daniel. \u201cSocial determinants of health in relation to firearm-related homicides in the United States: A nationwide multilevel cross-sectional study.\u201d PLoS medicine vol. 16,12 e1002978. 17 Dec. 2019, doi:10.1371/journal.pmed.1002978",
    "Branas, Charles C., Eugenia South, Michelle C. Kondo, Bernadette C. Hohl, Philippe Bourgois, Douglas J. Wiebe, and John M. MacDonald. \u201cCitywide cluster randomized trial to restore blighted vacant land and its effects on violence, crime, and fear.\u201d Proceedings of the National Academy of Sciences 115, no. 12 (2018): 2946-2951.",
    "Armstead, Theresa L., Natalie Wilkins, and Maury Nation. \u201cStructural and social determinants of inequities in violence risk: a review of indicators.\u201d Journal of community psychology 49, no. 4 (2021): 878-906.",
    "Centers for Disease Control and Prevention. Web-based injury statistics query and reporting system (WISQARS). 2022. https://www.cdc.gov/injury/wisqars/index.html.",
    "Kegler, Scott R., Thomas R. Simon, Marissa L. Zwald, May S. Chen, James A. Mercy, Christopher M. Jones, Melissa C. Mercado-Crespo et al. \u201cVital Signs: Changes in Firearm Homicide and Suicide Rates\u2014United States, 2019\u20132020.\u201d Morbidity and Mortality Weekly Report 71, no. 19 (2022): 656.",
    "Landen, Xander. \u201cChicago Mayor Lightfoot says city \u2018can\u2019t arrest our way\u2019 out of surging violence.\u201d Newsweek; July 23, 2021, https://www.newsweek.com/chicago-mayor-lightfoot-says-city-cant-arrest-our-way-out-surging-violence-1612653.",
    "Lozano, Alicia Victoria. \u201c\u2019You can\u2019t police your way out\u2019: Sacramento struggles for solution to gun violence. NBC News; https://www.nbcnews.com/news/us-news/-cant-police-way-sacramento-struggles-solution-gun-violence-rcna23138.",
    "United States Department of Justice, Office of Public Affairs. \u201cAttorney General Merrick B. Garland announces new effort to reduce violent crime.\u201d May 26, 2021, https://www.justice.gov/opa/pr/attorney-general-merrick-b-garland-announces-new-effort-reduce-violent-crime.",
    "Braga, Anthony A., Glenn L. Pierce, Jack McDevitt, Brenda J. Bond, and Shea Cronin. \u201cThe strategic prevention of gun violence among gang involved offenders.\u201d Justice Quarterly 25, no. 1 (2008): 132-162.",
    "Papachristos, Andrew V., Christopher Wildeman, and Elizabeth Roberto. \u201cTragic, but not random: The social contagion of nonfatal gunshot injuries.\u201d Social Science & Medicine 125 (2015): 139-150.",
    "National Institute for Criminal Justice Reform. \u201cWhy is gun violence surging across America?\u201d September 2021, https://nicjr.org/wp-content/uploads/2016/01/Why-Violence-is-Surging-FNL_1410212.pdf.",
    "National Network for Safe Communities. \u201cConsidering the place of streetwork in violence interventions.\u201d https://nnscommunities.org/wp-content/uploads/2014/04/NNSC-streetwork-final-2.pdf.",
    "Boston TenPoint Coalition. \u201cEmbracing the Challenge.\u201d https://btpc.org/about-us/.",
    "Spergel, Irving A., and Susan F. Grossman. \u201cThe Little Village Project: A Community Approach to the Gang Problem.\u201d Social Work 42, no. 5 (1997): 457, http://www.jstor.org/stable/23718333.",
    "Goldstein, Arnold P., \u201cGang intervention: A historical review,\u201d in The Gang Intervention Handbook, ed. Arnold P. Goldstein and C. Ronald Huff. Champaign, IL: Research Press, 1993: 21-51.",
    "Decker, Scott H., Tim S. Bynum, Jack McDevitt, Amy Farrell, and Sean Varano. \u201cStreet outreach workers: best practices and lessons learned: innovative practices from the Charles E. Shannon Jr. Community Safety Initiative Series.\u201d Institute on Race and Justice Publications, Paper 17 (2008), http://hdl.handle.net/2047/d20002519.",
    "Pottie, Kevin, and Olivia Magwood. \u201cCommunity-Based Mental Healthcare for Marginalized or Excluded Populations.\u201d Healthcare Papers 18, no. 2 (2019): 35-41.",
    "Braithwaite, Ronald L., and Ngina Lythcott. \u201cCommunity empowerment as a strategy for health promotion for black and other minority populations.\u201d JAMA 261, no. 2 (1989): 282-283.",
    "Munroe-Boag, Gill, and Maria Evangelou. \u201cFrom hard to reach to how to reach: A systematic review of the literature on hard-to-reach families.\u201d Research Papers in Education 27, no. 2 (2012): 3-4, doi:10.1080/02671522.2010.509515.",
    "\u201cThe Problem,\u201d Advance Peace, https://www.advancepeace.org/about/the-problem/.",
    "Mack, Melany, Ron Uken, and Jan VanDeMark Powers. \u201cPeople improving the community\u2019s health: community health workers as agents of change.\u201d Journal of Health Care for the Poor and Underserved 17, no. 1 (2006): 16-25.",
    "Mack, Melany, Ron Uken, and Jan VanDeMark Powers. \u201cPeople improving the community\u2019s health: community health workers as agents of change.\u201d Journal of Health Care for the Poor and Underserved 17, no. 1 (2006): 16-25.",
    "Spergel, Irving A., and Susan F. Grossman. \u201cThe Little Village Project: A Community Approach to the Gang Problem.\u201d Social Work 42, no. 5 (1997): 457, accessed April 10, 2022, http://www.jstor.org/stable/23718333.",
    "Goldstein, Arnold P., \u201cGang intervention: A historical review,\u201d in The Gang Intervention Handbook, ed. Arnold P. Goldstein and C. Ronald Huff. Champaign, IL: Research Press, 1993: 21-51.",
    "Decker, Scott H., Tim S. Bynum, Jack McDevitt, Amy Farrell, and Sean Varano. \u201cStreet outreach workers: best practices and lessons learned: innovative practices from the Charles E. Shannon Jr. Community Safety Initiative Series.\u201d Institute on Race and Justice Publications, Paper 17 (2008), accessed April 10, 2022, http://hdl.handle.net/2047/d20002519.",
    "Thomas, S.B., S. C. Quinn, A. Billingsley, and C. Caldwell. \u201cThe characteristics of northern black churches with community health outreach programs.\u201d American Journal of Public Health 84, no. 4 (April 1, 1994): 576.",
    "Collins, Wanda Lott. \u201cThe Black Church as a Practice Resource: Networking on Behalf of At-Risk African American Youth.\u201d Social Work & Christianity 33, no. 2 (2006): 181-186.",
    "\u201cEmbracing the Challenge,\u201d Boston TenPoint Coalition, accessed August 18, 2020, https://btpc.org/about-us/.",
    "Munroe-Boag, Gill, and Maria Evangelou. \u201cFrom hard to reach to how to reach: A systematic review of the literature on hard-to-reach families.\u201d Research Papers in Education 27, no. 2 (2012): 3-4, doi:10.1080/02671522.2010.509515.",
    "\u201cThe Problem,\u201d Advance Peace, accessed April 10, 2022, https://www.advancepeace.org/about/the-problem/.",
    "Jennings, Wesley G., George E. Higgins, Richard Tewksbury, Angela R. Gover, and Alex R. Piquero. \u201cA longitudinal assessment of the victim-offender overlap.\u201d Journal of Interpersonal Violence 25, no. 12 (2010): 2147-2174.",
    "Abt, Thomas. Bleeding Out: The Devastating Consequences of Urban Violence \u2013 and a Bold New Plan for Peace in the Streets. New York: Basic Books, 2019, 204-205.",
    "Free, Janese L. \u201c\u2018We\u2019re brokers\u2019: how youth violence prevention workers intervene in the lives of at-risk youth to reduce violence.\u201d Criminal Justice Review 45, no. 3 (September 2020): 281\u2013302, doi:10.1177/0734016820907663.",
    "Cullen, Francis T., John Paul Wright, and Mitchell B. Chamlin. \u201cSocial support and social reform: A progressive crime control agenda.\u201d Crime & Delinquency 45, no. 2 (1999): 188-207.",
    "Feeney, Brooke C., and Nancy L. Collins. \u201cA new look at social support: A theoretical perspective on thriving through relationships.\u201d Personality and Social Psychology Review 19, no. 2 (2015): 113-147.",
    "Hammack, Philip L., Maryse H. Richards, Zupei Luo, Emily S. Edlynn, and Kevin Roy. \u201cSocial support factors as moderators of community violence exposure among inner-city African American young adolescents.\u201d Journal of Clinical Child and Adolescent Psychology 33, no. 3 (2004): 450-462, doi:10.1207/s15374424jccp3303_3.",
    "Culyba, Alison J., Kenneth R. Ginsburg, Joel A. Fein, Charles C. Branas, Therese S. Richmond, and Douglas J. Wiebe. \u201cProtective effects of adolescent\u2013adult connection on male youth in urban environments.\u201d Journal of Adolescent Health 58, no. 2 (2016): 237-240.",
    "Decker, Scott H., Tim S. Bynum, Jack McDevitt, Amy Farrell, and Sean Varano. \u201cStreet outreach workers: best practices and lessons learned: innovative practices from the Charles E. Shannon Jr. Community Safety Initiative Series.\u201d Institute on Race and Justice Publications, Paper 17 (2008), http://hdl.handle.net/2047/d20002519.",
    "Branas, Charles, Shani Buggs, Jeffrey A. Butts, Anna Harvey, Erin M. Kerrison, Tracey Meares, Andrew V. Papachristos et al. \u201cReducing Violence Without Police: A Review of Research Evidence.\u201d (2020).",
    "Milam, Adam J., Shani A. Buggs, C. Debra Furr-Holden, Philip J. Leaf, Catherine P. Bradshaw, and Daniel W. Webster. \u201cChanges in attitudes toward guns and shootings following implementation of the Baltimore Safe Streets intervention.\u201d Journal of Urban Health 93, no. 4 (2016): 609-626, doi:10.1007/s11524-016-0060-y.",
    "\u201cWhat We Do,\u201d Cure Violence Global, https://cvg.org.",
    "\u201cThe Solution,\u201d Advance Peace, accessed April 11, 2022, https://www.advancepeace.org/about/the-solution/.",
    "The Health Alliance for Violence Intervention. \u201cWhat is a hospital-based violence intervention program (HVIP)?\u201d https://www.thehavi.org/what-is-an-hvip",
    "Frattaroli, Shannon, Keshia M. Pollack, Karen Jonsberg, Gregg Croteau, JuanCarlos Rivera, and Jennifer S. Mendel. \u201cStreetworkers, Youth Violence Prevention, and Peacemaking in Lowell, Massachusetts: Lessons and Voices from the Community.\u201d Progress in Community Health Partnerships: Research, Education, and Action 4, no. 3 (2010): 171-179, doi:10.1353/cpr.2010.0010.",
    "City of Oakland. \u201cOakland Unite: Oakland street outreach.\u201d http://oaklandunite.org/oakland-street-outreach/.",
    "Institute for Nonviolence Chicago. \u201cOutreach and conflict mediation.\u201d https://www.nonviolencechicago.org/our-programs.",
    "Cure Violence Global. \u201cWhat we do.\u201d https://cvg.org",
    "Heartland Alliance. \u201cREADI Chicago.\u201d https://www.heartlandalliance.org/readi/",
    "Chicago CRED. https://www.chicagocred.org",
    "Roca, Inc. \u201cOur intervention model.\u201d https://rocainc.org/work/our-intervention-model/.",
    "Youth ALIVE! \u201cThe Khadafy Washington Project.\u201d http://www.youthalive.org/khadafy-washington-project/.",
    "LIFE Camp, Inc. \u201cAbout us.\u201d https://www.peaceisalifestyle.com/about-us/lifecamp.",
    "Urban Peace Institute. \u201cOur work: Urban Peace Academy.\u201d https://www.urbanpeaceinstitute.org/our-work-urban-peace-academy.",
    "Butts, Jeffrey A., Caterina G. Roman, Lindsay Bostwick, and Jeremy R. Porter. \u201cCure Violence: a public health model to reduce gun violence. Annual Review of Public Health 36 (2015): 39-53.",
    "Buggs Shani A, Webster Daniel W, and Crifasi Cassandra K. Using synthetic control methodology to estimate effects of a Cure Violence intervention in Baltimore, Maryland. Injury Prevention 2022;28:61-67",
    "Branas, Charles, Shani Buggs, Jeffrey A. Butts, Anna Harvey, Erin M. Kerrison, Tracey Meares, Andrew V. Papachristos et al. \u201cReducing Violence Without Police: A Review of Research Evidence.\u201d (2020).",
    "Delgado, Sheila, Laila Alsabahi, and Jeffrey Butts. \u201cYoung men in neighborhoods with Cure Violence programs adopt attitudes less supportive of violence.\u201d DataBits. New York: John Jay Research and Evaluation Center (2017), accessed May 20, 2020, https://johnjayrec.nyc/wp-content/uploads/2017/03/databit201701.pdf.",
    "Milam, Adam J., Shani A. Buggs, C. Debra Furr-Holden, Philip J. Leaf, Catherine P. Bradshaw, and Daniel W. Webster. \u201cChanges in attitudes toward guns and shootings following implementation of the Baltimore Safe Streets intervention.\u201d Journal of Urban Health 93, no. 4 (2016): 609-626, doi:10.1007/s11524-016-0060-y.",
    "Milam, Adam J., C. Debra Furr-Holden, Philip Leaf, and Daniel Webster. \u201cManaging conflicts in urban communities: youth attitudes regarding gun violence.\u201d Journal of Interpersonal Violence, no. 1 (2016): 1-14, doi:10.1177/0886260516639584.",
    "Butts, Jeffrey A., Caterina G. Roman, Lindsay Bostwick, and Jeremy R. Porter. \u201cCure Violence: a public health model to reduce gun violence. Annual Review of Public Health 36 (2015): 39-53.",
    "Roman, Caterina G., Hannah J. Klein, and Kevin T. Wolff. \u201cQuasi-experimental designs for community-level public health violence reduction interventions: a case study in the challenges of selecting the counterfactual.\u201d Journal of Experimental Criminology 14 (2018): 179-180. https://doi.org/10.1007/s11292-017-9308-0.",
    "Webster, Daniel W., Jennifer M. Whitehill, Jon S. Vernick, and Frank C. Curriero. \u201cEffects of Baltimore\u2019s Safe Streets Program on gun violence: a replication of Chicago\u2019s CeaseFire Program.\u201d Journal of Urban Health 90, no. 1 (2013): 27-40.",
    "Buggs Shani A, Webster Daniel W, and Crifasi Cassandra K. Using synthetic control methodology to estimate effects of a Cure Violence intervention in Baltimore, Maryland. Injury Prevention 2022;28:61-67",
    "Matthay, Ellicott C., Kriszta Farkas, Kara E. Rudolph, Scott Zimmerman, Melissa Barragan, Dana E. Goin, and Jennifer Ahern. \u201cFirearm and nonfirearm violence after Operation Peacemaker Fellowship in Richmond, California, 1996-2016.\u201d American Journal of Public Health 109, (November 2019): 1605-1611.",
    "Corburn, Jason, Yael Nidam, and Amanda Fukutome-Lopez. \u201cThe Art and Science of Urban Gun Violence Reduction: Evidence from the Advance Peace Program in Sacramento, California.\u201d Urban Science 6.1 (2022): 6.",
    "Grimm, Andy. \u201cArrests, shootings plunged among those who took part in anti-violence program, even as crime spiked in city, new study finds.\u201d Chicago Sun-Times, https://chicago.suntimes.com/crime/2022/4/21/23004981/readi-chicago-anti-violence-gun-university-uchicago.",
    "Giffords Law Center to Prevent Gun Violence. \u201cOn the front lines: elevating the voices of frontline workers. October 29, 2021, https://giffords.org/lawcenter/report/on-the-front-lines-elevating-the-voices-of-violence-intervention-workers/",
    "Maguire, Edward R., Megan T. Oakley, and Nicholas Corsaro. \u201cEvaluating cure violence in Trinidad and Tobago.\u201d Inter-American Development Bank, 2018.",
    "Huguet, Rachel, Janet Li, Caroline Servat, and Katharine Stofer. \u201cCost-Benefit Analysis: Operation Peacemaker.\u201d University of Southern California Sol Price School of Public Policy, https://www.advancepeace.org/wp-content/uploads/2017/04/6-USC_ONS_CBA.pdf.",
    "New York City Office to Prevention Gun Violence. Interventions; https://www1.nyc.gov/site/peacenyc/interventions/crisis-management.page.",
    "Pearl, Betsy. NeighborhoodStat: Strengthening public safety through community empowerment. Center for American Progress; https://www.americanprogress.org/article/neighborhoodstat-strengthening-public-safety-community-empowerment/.",
    "Muhammad, Davis. Oakland\u2019s successful gun violence reduction strategy January 2019. National Institute for Criminal Justice Reform; https://nicjr.org/wp-content/uploads/2018/02/Oakland\u2019s-Successful-Gun-Violence-Reduction-Strategy-NICJR-Jan-2018.pdf.",
    "McLively, Mike, and Brittany Nieto. A Case study in hope: lessons from Oakland\u2019s remarkable reduction in gun violence. Giffords Law Center to Prevent Gun Violence, Faith in Action, and the Black and Brown Gun Violence Prevention Consortium; https://policingequity.org/images/pdfs-doc/reports/A-Case-Study-in-Hope.pdf",
    "P. Jeffrey Brantingham, George Tita & Denise Herz The Impact of the City of Los Angeles Mayor\u2019s Office of Gang Reduction and Youth Development (GRYD) Comprehensive Strategy on Crime in the City of Los Angeles; Justice Evaluation Journal, (2021) 4:2, 217-236, DOI: 10.1080/24751979.2021.1887709",
    "Advancement Project. A call to action: Los Angeles\u2019 quest to achieve community safety. https://www.advancementprojectca.org/wp-content/uploads/2015/09/imce/ExecutveSummary.pdf.",
]

# For each endnote that ends in a bare URL, the exact title substring (verbatim
# within that endnote) that the generators hyperlink instead of printing the raw
# address. Anchoring on the title of the cited work -- never the author -- gives
# descriptive link text (WCAG 2.4.4). Keyed by 1-based endnote number.
ENDNOTE_LINKS = {
    6: "The impact of spikes in handgun acquisitions on firearm-related harms",
    7: "New data suggests a connection between pandemic gun sales and increased violence.",
    8: "A year in review: 2020 gun deaths in the U.S.",
    9: "Violence spike of 2020 widened familiar safety gap between city neighborhoods, University of Chicago Crime Lab analysis shows.",
    26: "Web-based injury statistics query and reporting system (WISQARS)",
    28: "Chicago Mayor Lightfoot says city \u2018can\u2019t arrest our way\u2019 out of surging violence.",
    29: "\u2019You can\u2019t police your way out\u2019: Sacramento struggles for solution to gun violence",
    30: "Attorney General Merrick B. Garland announces new effort to reduce violent crime.",
    33: "Why is gun violence surging across America?",
    34: "Considering the place of streetwork in violence interventions.",
    35: "Embracing the Challenge.",
    36: "The Little Village Project: A Community Approach to the Gang Problem.",
    38: "Street outreach workers: best practices and lessons learned: innovative practices from the Charles E. Shannon Jr. Community Safety Initiative Series.",
    42: "The Problem",
    45: "The Little Village Project: A Community Approach to the Gang Problem.",
    47: "Street outreach workers: best practices and lessons learned: innovative practices from the Charles E. Shannon Jr. Community Safety Initiative Series.",
    50: "Embracing the Challenge",
    52: "The Problem",
    60: "Street outreach workers: best practices and lessons learned: innovative practices from the Charles E. Shannon Jr. Community Safety Initiative Series.",
    63: "What We Do",
    64: "The Solution",
    65: "What is a hospital-based violence intervention program (HVIP)?",
    67: "Oakland Unite: Oakland street outreach.",
    68: "Outreach and conflict mediation.",
    69: "What we do.",
    70: "READI Chicago.",
    71: "Chicago CRED",
    72: "Our intervention model.",
    73: "The Khadafy Washington Project.",
    74: "About us.",
    75: "Our work: Urban Peace Academy.",
    79: "Young men in neighborhoods with Cure Violence programs adopt attitudes less supportive of violence.",
    83: "Quasi-experimental designs for community-level public health violence reduction interventions: a case study in the challenges of selecting the counterfactual.",
    88: "Arrests, shootings plunged among those who took part in anti-violence program, even as crime spiked in city, new study finds.",
    89: "On the front lines: elevating the voices of frontline workers",
    91: "Cost-Benefit Analysis: Operation Peacemaker.",
    92: "Interventions",
    93: "NeighborhoodStat: Strengthening public safety through community empowerment",
    94: "Oakland\u2019s successful gun violence reduction strategy",
    95: "A Case study in hope: lessons from Oakland\u2019s remarkable reduction in gun violence",
    97: "A call to action: Los Angeles\u2019 quest to achieve community safety",
}

# Every endnote containing a URL must declare a title anchor, and each anchor
# must be a verbatim substring of its endnote (so the link cannot mis-target).
for _i, _note in enumerate(ENDNOTES, start=1):
    if "http" in _note:
        assert _i in ENDNOTE_LINKS, f"endnote {_i} has a URL but no link anchor"
        assert ENDNOTE_LINKS[_i] in _note, f"endnote {_i} anchor not a substring"


# Editorial note appended to all deliverables (clearly marked as NOT original).
EDITORIAL_NOTE = (
    "This is a faithful, accessibility-remediated (WCAG 2.1 AA) digital edition of "
    "Shani Buggs\u2019s July 2022 Arnold Ventures essay. The text and 97 endnotes are "
    "transcribed verbatim from the source PDF; in-text citation numbers and endnotes "
    "are linked for keyboard and screen-reader navigation. No wording, data, or "
    "citations were added, removed, or altered. Where an endnote listed a bare web "
    "address, that link now sits on the title of the cited work rather than being "
    "printed as a raw URL, so the reference reads clearly for screen-reader and "
    "keyboard users. This note and the navigation scaffolding are the only editorial "
    "additions."
)

assert len(ENDNOTES) == 97, f"expected 97 endnotes, got {len(ENDNOTES)}"
