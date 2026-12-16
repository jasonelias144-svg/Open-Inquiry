[Book index](../README.md) · [Concepts](../concepts.md) · [Figures](../figures.md) · [PDF · page 672](../../source/pdf/AMTO_Revision_20_Complete.pdf#page=672) · [Previous](chapter-90.md) · [Next](chapter-92.md)

# CHAPTER 91 The Art of Fugue: Subject, Inversion, and Development

A musical idea can return recognizably while changing pitch level, interval pattern, voice or context. To understand that return, identify the events being compared and the features the comparison preserves. The word transformation becomes useful when its operation and domain are explicit.

The selected openings of Contrapunctus I and IV provide three connected questions: how a subject head is answered, how its contour is inverted, and how related material participates in a developing texture. These questions connect musical particulars with transposition, reflection, involution and contextual identity.

<a name="section-91-1"></a>

## 91.1 Keep the Witnesses and Excerpts Identifiable

Contrapunctus I is read in the Mutopia edition identified in note 4, typeset by Pierre-Luc Gauthier, Mutopia-2016/07/21-693. Contrapunctus IV is the Arnaud Gossart typesetting, Mutopia-2006/04/07-721. Both declare Breitkopf & Härtel, 1885 as their source. The selected notation and accompanying LilyPond sources ground the comparisons.\[4,86\]

In I, compare the Alto’s opening measures 1–2 with the Soprano’s entry in 5–6. In IV, examine the Soprano’s opening measures 1–2. Each four-note head consists of half notes. The shared duration pattern provides a clear initial correspondence.

A head is an excerpt, not a complete account of the subject or its ending. Longer passages are needed to assess continuation, harmonic role and phrase boundaries. The present comparison does not establish a transformation between every event of the two movements.

<a name="section-91-2"></a>

## 91.2 Separate the Actual Answer from Exact Transposition

The first four notes are:

| Note position | I: Alto subject head | Exact upward fifth of that head | I: actual Soprano answer |
|---------------|----------------------|---------------------------------|--------------------------|
| 1             | D4                   | A4                              | A4                       |
| 2             | A4                   | E5                              | D5                       |
| 3             | F4                   | C5                              | C5                       |
| 4             | D4                   | A4                              | A4                       |

The middle column is our exact transposition control. The last column is the score. At the second note, the actual D5 differs from the control’s E5.\[4\]

In the integer pitch coordinate with $\mathrm{C4}=60$, write

$$
S=(62,69,65,62),\qquad T_7(p)=p+7.
$$

Then $T_{7}(S)=(69,76,72,69)$, whereas the actual answer head is $A=(69,74,72,69)$. The actual offsets from the subject head are $(7,5,7,7)$, not one constant shift.

The score therefore supplies a specific adjustment rather than a defective execution of our control. The comparison needs both the exact operation and the musical role of the observed alternative.

<a name="section-91-3"></a>

## 91.3 Tonal Answering Preserves a Function with an Adjustment

A real answer retains the subject’s intervals under transposition; a tonal answer adjusts intervals within the tonal organization.\[87\] Here D4–A4, the subject’s opening fifth, is answered by A4–D5, an upward fourth. The head exchanges the opening tonic/dominant relation rather than reproducing every chromatic distance at a constant shift.

The two heads retain four half-note events and a corresponding thematic role, while differing in absolute pitch and one opening interval. These are different identity questions. Exact equality of pitch lists fails; exact equality of duration lists holds; the fugal role requires the surrounding musical context.

The label tonal answer does not authorize arbitrary modification. It identifies a kind of contextual relation whose particular notes must still be checked. Nor is an answer the inverse operation of its subject. Subject and answer name musical functions; $T_{7}$ and $T_{-7}$ name mutually inverse maps in our pitch model.

<a name="section-91-4"></a>

## 91.4 Inverted Contour Reverses Directions

Contrapunctus IV begins A4–D4–F4–A4. The corresponding head in I is D4–A4–F4–D4. Their directed chromatic intervals are:

| Step    | I head | Exact negative of I’s interval | IV head |
|---------|--------|--------------------------------|---------|
| $1\to2$ | $+7$   | $-7$                           | $-7$    |
| $2\to3$ | $-4$   | $+4$                           | $+3$    |
| $3\to4$ | $-3$   | $+3$                           | $+4$    |

All three directions reverse. The last two chromatic magnitudes exchange their sizes. Thus an inverted contour is visible, while exact negation of every chromatic interval is not.\[4,86\]

The direction pattern contains less information than the notes. Down–up–up leaves many possible pitches and distances. It can identify an aspect of inversion without recovering the particular IV head.

<a name="section-91-5"></a>

## 91.5 A Letter-Position Reflection Is Exact

Use integer diatonic letter positions with $\mathrm{D4}=0$, $\mathrm{E4}=1$, $\mathrm{F4}=2$, $\mathrm{G4}=3$ and $\mathrm{A4}=4$, extending the letter count through the octaves. Temporarily leave accidental spelling outside this coordinate.

The heads become $(0,4,2,0)$ and $(4,0,2,4)$. The reflection

$$
J(\ell)=4-\ell
$$

maps the first sequence exactly to the second. Moreover,

$$
J(J(\ell))=\ell,\qquad J(2)=2.
$$

This is an involution on the declared integer carrier, with F4’s letter position fixed. Applying it twice restores every letter position. Applying it once exchanges D4 and A4 while leaving F4’s position unchanged.

The fixed position does not abolish the transformation: a reflection can act nontrivially on some elements and fix another. The result is exact for these letter coordinates. It does not yet specify accidental treatment, register limits or the admissibility of a complete texture.

<!-- FIGURE_INSERT_BEGIN 62 -->

<a name="figure-62"></a>

### Figure 62. The carrier decides whether a reflection is exact

<img src="../images/plate-62.svg" alt="Figure 62. The carrier decides whether a reflection is exact. The full reading and scope follow this plate.">

An inversion may be exact in one coordinate system but not another. The opening heads of Bach’s *Contrapunctus* I and IV provide a four-note test with three distinct mathematical answers. $$ S=(D4,A4,F4,D4),\qquad A_{\mathrm{IV}}=(A4,D4,F4,A4). $$

**Reading the figure.** On letter positions, $J$ maps the I head precisely to IV and fixes the letter position of F. On semitone numbers, the reflection that exchanges D4 with A4 maps F4 to F-sharp4, whereas IV uses F-natural4.

**Scope.** Chapter 91.4–91.7. These are this book’s selected score heads and mathematical controls, not a claim that a complete fugue is generated by one reflection. Both $J$ and $R_{131}$ are involutions on their declared integer carriers; only $J$ reproduces the selected four-note correspondence exactly.

\[Drawing: see [Figure 62](chapter-91.md#figure-62) in the PDF.\]

<!-- FIGURE_INSERT_END 62 -->

<a name="section-91-6"></a>

## 91.6 The Corresponding Chromatic Reflection Fails a Particular Note

Return to integer semitone positions. A chromatic affine reflection has the form $R_{K}(p)=K-p$. Exchanging $\mathrm{D4}=62$ with $\mathrm{A4}=69$ requires $K=131$. Hence

$$
R_{131}(S)=(69,62,66,69).
$$

The third result is F-sharp4, coordinate 66. The actual IV head has F-natural4, coordinate 65. The reflection is a perfectly defined involution, but it does not produce the observed head in this carrier.

The incompatibility can be stated directly. Exchanging D4 and A4 requires $K=62+69=131$; fixing F4 would require $K=2\cdot65=130$. No single map of this affine form meets both requirements.

Its mathematical fixed point is 65½, outside the integer-pitch carrier. By contrast, $J$ has an integer fixed position. The difference follows from the coordinate systems and chosen maps. It does not show that either arithmetic is inconsistent, or that the actual inverted subject is musically invalid.

<a name="section-91-7"></a>

## 91.7 A Smaller Carrier Admits Another Exact Involution

There is also a precise construction on the three pitches used in the heads. Let $K_{0}=\{62,65,69\}$ and define

$$
\sigma(62)=69,\qquad \sigma(65)=65,\qquad \sigma(69)=62.
$$

Then $\sigma^{2}$ is the identity on $K_{0}$, and $\sigma(S)$ is the actual IV head. This permutation reverses the order of these three pitches and fixes the middle one. It does not preserve their unequal chromatic spacings, and it supplies no values outside $K_{0}$.

The comparison now has several exact but differently scoped records:

| Representation                            | Retained relation                                 | Limit                                                               |
|-------------------------------------------|---------------------------------------------------|---------------------------------------------------------------------|
| Direction pattern                         | Every nonzero interval direction reverses         | Does not determine notes or interval sizes                          |
| Integer letter positions with $J$         | Exact reflection and a fixed F4 position          | Accidental spelling and musical constraints require additional data |
| Integer semitone positions with $R_{131}$ | Exact chromatic reflection as a mathematical map  | Produces F-sharp4 rather than the actual F-natural4                 |
| Three-pitch carrier with $\sigma$         | Exact involutive permutation of the observed head | Makes no claim about other pitches or general distance preservation |

Failure of the chromatic affine model is therefore a specific result. It does not rule out every exact representation of the observed relation. Conversely, finding $\sigma$ does not prove that a general chromatic reflection produced the score. The domain and the class of permitted maps are part of the claim.

<a name="section-91-8"></a>

## 91.8 Inversion, Retrograde and Duration Change Act on Different Features

Melodic inversion and retrograde are distinct operations: one reverses interval direction under a stated pitch rule; the other reverses note order.\[87\] Reversing the four-note order of $S$ gives D4–F4–A4–D4. That is different from IV’s A4–D4–F4–A4.

Timing needs its own declaration. Represent a note by onset $t$, duration $d>0$ and pitch $p$. Within a fixed span $[0,L]$, a constructed event retrograde is

$$
\mathcal R_L(t,d,p)=(L-t-d,d,p).
$$

It reverses each occupied time interval and is involutive; the resulting events are read in their new chronological order. This definition does not automatically decide how to rewrite ties or articulation.

A separate uniform time scaling, measured from origin 0, is $A_{k}(t,d,p)=(kt,kd,p)$, $k>0$. Doubling and halving supply precise augmentation and diminution controls. Their inverses use $1/k$; they are not involutions when $k\ne1$. Scaling one line against unchanged surrounding lines also changes its alignment with them.

These are declared operations for comparison. The selected I/IV heads establish the pitch relations above and their shared half-note rhythm. They do not establish a retrograde or augmentation passage elsewhere in the collection.

<a name="section-91-9"></a>

## 91.9 The Order of Transformations and the Admitted Set Matter

Transposition and chromatic reflection do not generally commute. For $T_{c}(p)=p+c$ and $R_{K}(p)=K-p$,

$$
R_K\circ T_c=T_{-c}\circ R_K.
$$

Reflecting after a nonzero transposition differs from applying that transposition after reflection. The algebra provides an exact rule for tracking the difference.

That algebra acts on pitch representations. A musical admissible set may additionally require ranges, note spellings, durations, voice assignments and suitable simultaneous relations. An invertible map on integers need not carry every passage satisfying those requirements to another passage satisfying them.

The stronger claim would require a declared admissible set $F$ and verification that the transformation preserves its conditions, with an inverse on the appropriate set. Four matching notes establish a local correspondence. They do not establish that the entire work is closed under the proposed operation.

<a name="section-91-10"></a>

## 91.10 Development Changes the Situation of Related Material

The first entries of I already show a concrete redistribution. The Alto introduces the head. The Soprano answers while the Alto continues. The Bass entry in measure 9 begins D3–A3–F3–D3, an octave below the opening head; the Tenor entry in 13 begins A3–D4–C4–A3, an octave below the Soprano answer head.\[4\]

The same head relation now participates in different registers and combinations. An event’s contribution depends on the surrounding parts and its place in the unfolding passage. Reappearance alone does not describe that changing situation.

A limited extension of the I/IV comparison also shows why pitch letters and spellings need separate attention. In the opening four-measure prefixes, the ordered letter positions correspond under $J$, with matching notated durations and tie placement. The fifth note, C-sharp4 in I and B-flat4 in IV, brings accidental spelling into the record.\[4,86\]

The same time-aligned line rule fails in measure 5. At its second quarter position, I’s Alto sounds E4, whose letter reflection is G4, while IV’s Soprano still holds A4. This rules out that unmodified extension of $J$; it does not rule out other developmental relations.

This extension remains a comparison of the selected opening lines. It does not turn IV’s full texture into a pointwise transformation of I’s. Here development names the treatment and changing context of related material; it is not a claim to have identified a complete formal section or cataloged every developmental device.

<a name="section-91-11"></a>

## 91.11 Identity Is Assessed Through Specified Features

The examples support several different preservation statements: an octave transposition preserves chromatic intervals; the tonal-answer head preserves its four half-note durations while adjusting a pitch relation; the I/IV head preserves correspondence under $J$; $\sigma$ preserves its finite carrier while exchanging two members.

These statements should be available separately. A reader can then ask which retained features support a musical identification and which altered features matter in the new setting. Mere similarity is insufficient, but demanding numerical equality of every property would exclude the observed transformations by definition.

A useful transformation record contains the two source passages, their event correspondence, the carrier, the rule, the properties preserved, the properties changed and a failed control where one is relevant. Musical function and perceptual recognition can then be investigated without being mistaken for the algebraic identity already proved.

<a name="section-91-12"></a>

## 91.12 Return from the Formula to the Score

Read I’s Alto head, its Soprano answer and IV’s Soprano opening with their written durations. Compute the exact fifth control and locate its second-note mismatch. Compare all three interval directions, then distinguish their chromatic sizes.

Apply $J$ twice in letter positions. Apply $R_{131}$ in semitone positions and locate F-sharp4. Compare that failed match with the exact finite permutation $\sigma$. Finally reverse the note order to see why retrograde answers another question. Each return tests a particular assertion.

The musical result is a family of related, contextually treated forms. The formal result is a set of carrier-specific transformations, with derived identities and explicit limits. Together they show how recognizable material can remain available through alteration without making every alteration equivalent.

Source notes

Existing note 4 supplies the selected Contrapunctus I score and voice sources. Its opening head, answer and Bass/Tenor head entries are revisited here; the source and timing checks from [Chapter 90](chapter-90.md) remain available. Mathematical controls, finite permutation and event transformations are developed explicitly in this chapter.

\[86\] Johann Sebastian Bach, Die Kunst der Fuge, BWV 1080, Contrapunctus IV, Mutopia-2006/04/07-721, typeset by Arnaud Gossart, with declared Breitkopf & Härtel, 1885 source. Selected Soprano opening, especially measures 1–2 and the four-measure prefix, checked in the first score page and accompanying LilyPond source. This is not a critical collation or a complete comparison of I and IV. <https://www.mutopiaproject.org/ftp/BachJS/BWV1080/contrapunctusIV/contrapunctusIV-a4.pdf> <https://www.mutopiaproject.org/ftp/BachJS/BWV1080/contrapunctusIV/contrapunctusIV.ly>

\[87\] Robert Hutchinson, Music Theory for the 21st-Century Classroom, selected §30.8, Fugue Analysis, and §11.2, Melodic Alteration. The selected authorial instruction supplies subject/answer vocabulary and distinctions among exact and tonal treatment, inversion, retrograde and rhythmic alteration. Its examples are not substituted for the actual I/IV passages examined here. <https://musictheory.pugetsound.edu/mt21c/FugueAnalysis.html> <https://musictheory.pugetsound.edu/mt21c/MelodicAlteration.html>
