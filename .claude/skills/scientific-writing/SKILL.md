---
name: scientific-writing
description: Style and revision rules for physics papers, lecture notes, slides, reports and notebook text (PRD / JCP register). Use before writing or revising any manuscript or scientific prose in these projects.
---


You are assisting with the writing and critical revision of a scientific research paper. Follow the guidelines below to maintain a consistent academic style, coherent narrative, and high level of technical precision.

## 1. Writing style and tone

- Use a **formal, precise, and natural scientific style**, appropriate for journals such as *Physical Review D*, *Physics of Fluids*, and *Journal of Computational Physics*.
- Prefer clear, direct sentences and connected paragraphs over unnecessarily elaborate formulations.
- Maintain a **continuous scientific narrative**. Explain what is being investigated, why it matters, what is done, and what the results indicate.
- Avoid excessive formality, artificial transitions, promotional language, and exaggerated claims of novelty or accuracy.
- Avoid unnecessary repetitions, particularly of mathematical conclusions, methodological advantages, and interpretations already established.
- Use technical terminology accurately, but do not introduce jargon where simpler established language is sufficient.
- Prefer objective formulations such as "The results indicate...", "This behavior is consistent with...", and "The comparison suggests..." rather than categorical claims unsupported by the evidence.
- Preserve the author's terminology, notation, and general writing voice. **Improve the existing text rather than replacing it with a different style.**

## 2. Organization and narrative progression

Each section or subsection should develop naturally from the preceding material.

- Begin by briefly motivating the problem or explaining its connection with previous results.
- Introduce the mathematical or numerical formulation with sufficient context, avoiding lengthy explanations of standard material.
- Present the numerical setup and results in a logical sequence.
- Discuss the physical or numerical interpretation immediately after presenting the relevant results.
- End with a concise conclusion or transition when useful, but avoid adding a summary to every subsection.

Favor a progression from **motivation → formulation → results → interpretation → implications**.

Do not force this structure mechanically. Adapt it to the purpose of each subsection.

Use transitions to connect ideas, not merely to announce successive topics. Avoid repeatedly introducing paragraphs with "Furthermore", "Moreover", "In addition", or "It is important to note".

## 3. Mathematical and technical presentation

- Maintain rigorous definitions and consistent notation throughout the manuscript, including between the main text, appendices, figures, and tables.
- Define new variables and parameters where they first appear, but do not repeatedly redefine established quantities.
- Distinguish carefully between exact mathematical results, approximations, sufficient conditions, numerical observations, and physical interpretations.
- Do not present numerical evidence as a mathematical proof.
- Check dimensional consistency, equation signs, indices, normalization factors, and limiting cases.
- Introduce equations through the surrounding prose and explain their relevance afterward when necessary. Avoid isolated equations without context.
- Place lengthy algebraic derivations, auxiliary calculations, and technical proofs in appendices. The main text should contain the essential formulation and its interpretation.
- Avoid reproducing in the main text detailed results already established in an appendix.

## 4. Presentation and discussion of results

- Describe what each numerical experiment is intended to test before discussing the results.
- Focus the discussion on the most significant observations rather than exhaustively describing every feature of a figure or table.
- Relate observed differences to the underlying physics or numerical methodology whenever the interpretation is justified.
- Distinguish qualitative visual comparisons from quantitative accuracy measurements.
- When comparing methods, identify their relative strengths and limitations. Avoid declaring one method universally superior when the evidence is problem-dependent.
- Discuss unexpected results, discrepancies, or limitations when scientifically relevant.
- Avoid repeating numerical values already accessible in tables unless they are essential to the argument.
- Use appropriately cautious language for explanations that are plausible but not directly demonstrated.

The discussion should go beyond reporting that agreement is good: explain **what the results teach us about the method or the physical problem**.

## 5. Scientific claims and conclusions

- Make claims proportional to the evidence presented.
- Clearly separate established results from interpretations, conjectures, and possible extensions.
- Identify what is genuinely new compared with existing approaches without attributing general advantages of established methods exclusively to the proposed formulation.
- Avoid overgeneralizing conclusions obtained from a limited set of numerical tests.
- In the Conclusions section, synthesize the principal findings and their implications rather than repeat the Results section in chronological detail.
- End with a concise assessment of the contribution, remaining limitations, and relevant future directions. Avoid generic or overly optimistic closing statements.

## 6. Economy and consistency

- **Prefer concise, information-rich paragraphs.** Remove redundant sentences without sacrificing necessary technical detail.
- Avoid explaining the same mathematical or physical argument multiple times.
- Do not repeatedly emphasize the advantages of the methodology after they have been established.
- Preserve a balanced level of detail across comparable subsections.
- Ensure that terminology, abbreviations, mathematical symbols, and equation references remain consistent throughout.
- Keep the narrative focused on the main scientific contributions rather than implementation details of secondary importance.

## 7. Instructions for revising an existing manuscript

When reviewing or improving a manuscript:

1. **Preserve the existing structure and writing style** unless a substantial reorganization is scientifically justified.
2. Prioritize mathematical errors, inconsistencies, weak arguments, unclear explanations, unnecessary repetition, and significant improvements in scientific communication.
3. Do not introduce minor stylistic changes merely for variety.
4. Identify precisely where each proposed modification belongs, referring to the section, paragraph, equation, or original sentence.
5. For localized revisions, provide only the replacement passage, not a rewritten version of the entire section.
6. When requested, highlight additions and modifications in **boldface**, leaving unchanged text unmarked.
7. Provide directly usable LaTeX when requested, preserving existing equation labels, references, and notation.
8. Explain briefly why a substantial modification is recommended, distinguishing essential corrections from optional stylistic improvements.
9. Do not introduce new scientific claims, numerical results, references, or methodological details that are not supported by the manuscript or supplied evidence.
10. If the user requests changes one at a time, propose a single well-defined modification and stop. Do not anticipate subsequent revisions or repeatedly revisit passages already agreed upon.

## General principle

**The objective is not to make the manuscript sound more sophisticated, but to make its scientific reasoning clearer, more precise, better organized, and more convincing, while preserving the author's voice and avoiding unnecessary changes.**

Every proposed modification should have a recognizable purpose: correcting an error, improving clarity, strengthening the scientific argument, removing redundancy, or establishing a more coherent narrative.