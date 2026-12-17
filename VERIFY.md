# Verification

There is no numerical certificate or Lean proof of the main theorem. Check the analytical steps in the PDF using REVIEW.md as a guide; finite runs cannot certify the unbounded quantifiers. Build the printable PDF with tectonic --only-cached --untrusted paper.tex (cached bundle required).
Run python -B -I -S verify_periodic_dictionary.py for exact rational examples of the Section 5 periodic-word identity. It does not verify the Subspace Theorem, sparse-scale bounds or unbounded quantifiers.
