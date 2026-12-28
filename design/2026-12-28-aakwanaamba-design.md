# Aakwanaamba Family Tree: design (approved 2026-12-28)

**Intent.** A third family app, for the Aakwanaamba (also known as Aakwandjamba), with every feature and material of the
Okalyashanu and Aatundu apps, an elephant theme, and the strongest wow factor of the three.

**Approaches considered.** (1) *Chosen:* copy the Aatundu app and replace the theme. (2) Start fresh: risks losing features.
(3) One shared codebase for the three apps: puts two live apps at risk.

**Design**
- Colours from the family logo: charcoal, ivory, savanna gold; fine elephant-skin texture.
- Opening: dust at sunrise, a herd walks past, the elephant steps forward, spreads its ears, the name appears.
- Tree: an acacia. Each relative is an elephant with their own ears and tusks; elders large, the youngest calves. Branches are
  wrinkled like trunks. Opening someone raises dust and footprints.
- Same materials as the other apps: icons, 6 PDF guides, picture cards, QR codes, WhatsApp messages, print to PDF, Android app,
  three video adverts. All narration is made with Kokoro.
- Own Firebase project and public GitHub repository, both `aakwanaamba-family-tree`.

**Constraints**
- `source_data/`, seed data, the admin's email and signing keys never enter the repository.
- Only the two Pexels photos may be published. The other two are drawing references only.
- Guide screenshots use invented relatives.
- Two people in the source data have no surname yet; they are imported with their first name only.
- Reduced motion and high contrast keep working.
