---
geometry: margin=0.85in
fontsize: 11pt
pagestyle: empty
mainfont: Latin Modern Roman
header-includes:
  - \usepackage{parskip}
  - \usepackage{xcolor}
  - \definecolor{toconfirm}{RGB}{142,68,173}
---

Department of Mechanical Engineering\
Brigham Young University\
Provo, UT 84602, USA

31 December 2026

Professor Tong-Yi Zhang, Editor-in-Chief\
Dr. Ankit Agrawal, Dr. Jie Wang and Dr. Sheng Sun, Guest Editors\
*Journal of Materials Informatics*

Dear Professor Zhang and Guest Editors,

We submit our manuscript "Experiment-Driven Bayesian Optimization of the
Impact Response of Multi-Material 3D-Printed Tensegrity-Inspired Structures"
by Marcus E. Madsen, Audrey K. Christiansen, Jinkwan Han, Justin Bal,
Jeffrey R. Hill and Sterling G. Baird for consideration as a Research Article. This article is
for the Special Topic AI-Driven Inverse Design and Automated Platforms for
Metamaterials.

The paper reports a closed loop between design, fabrication and testing in
which every evaluation is a physical experiment. A Gaussian-process model
chose three batches of nine designs of a three-strut tensegrity prism,
printed in one piece from a hard and a soft polymer, and each batch's
drop-test results went back to the model before the next batch was chosen.
We present the prism as a candidate unit cell for impact-absorbing
architected materials, without claiming lattice results. The work answers
the special topic's call for closed-loop workflows in which real
experimental data feed back into the algorithm, and it reports three things
such a loop needs that simulation studies do not: a measured error budget
from printing one batch three times, the replication rule that follows from
it, and a check of whether a measured objective means what it was meant to
mean.

We have written the results as the evidence supports them. The model ranked
its final batch before testing with a Spearman correlation of 0.82. The value
of the best single print of that batch (0.803) is unconfirmed: three later
copies, tested in sessions with instrument faults, read 0.91 to 0.97. High-speed
video of 27 specimens suggests that the second objective, a rebound index,
mainly tracks stiffness rather than the energy a specimen absorbs. The paper
gives the hypervolume with and without
that print and for other reference points, and reports the campaign as it
was run. The code and data are public
(<https://github.com/vertical-cloud-lab/tensegrity-optimization>, software
archive <https://doi.org/10.5281/zenodo.25076912>), and the Supplementary
Materials hold the full replicate record.

We plan to post a preprint of this manuscript on ChemRxiv under a CC BY 4.0
license and will send its DOI to the editorial office once it is assigned.
\textcolor{toconfirm}{[Keep or
delete: An extended abstract of early campaign results was presented at the
ASME IDETC-CIE 2026 conference.]} The manuscript is not under consideration
elsewhere, and all authors have approved this submission. We used AI tools in
this work and describe them in the AI and AI-assisted tools statement.
\textcolor{toconfirm}{[Proposed in place of that sentence; Sterling to decide
how to raise this with the journal: AI tools were integral to how this work
was done. Under our direction, coding agents wrote most of the analysis and
figure code and drafted text, and we checked their output. We disclose this
under the journal's policy on methodological use of AI (author instructions,
section 7.1). Section 2.6 and the Declaration of Generative AI Use name each
tool, model and maker.]} The
authors declare no conflicts of interest. We declare that there is no
academic misconduct in this manuscript. Suggested reviewers are listed in
the submission form.

Sincerely,

Jeffrey R. Hill and Sterling G. Baird (corresponding authors)\
jeff.hill@byu.edu; sterling.baird@byu.edu
