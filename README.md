# /redesign

**FR** · [EN](#english)

Une seule commande pour Claude Code qui refait tout ton site : système de design, chaque page, accessibilité, SEO, conversion, plus une vérification sécurité et légale (France/UE). Avec ou sans thème.

## Installation

Dans Claude Code :

```
/plugin marketplace add Lutsssss/SCredesign
/plugin install redesign@scredesign
```

Sans le système de plugins : copie les dossiers `skills/redesign` et `skills/regles-sites-web` dans `~/.claude/skills/`.

## Utilisation

Ouvre Claude Code dans le dossier de ton site, puis :

| Commande | Effet |
|---|---|
| `/redesign` | Garde ton identité (couleurs, logo, polices) et améliore tout le reste |
| `/redesign minimal` | Épuré, beaucoup d'espace, une seule couleur d'accent |
| `/redesign luxe` | Premium : serif élégante, tons sombres ou crème, animations lentes |
| `/redesign brutal` | Néo-brutaliste : bordures épaisses, ombres dures, couleurs franches |
| `/redesign glass` | Liquid Glass façon Apple : verre qui réfracte, reflets, capsules |
| `/redesign editorial` | Studio éditorial : blanc cassé, logo géant, animations fluides au scroll |
| `/redesign "boulangerie chaleureuse"` | Thème sur mesure à partir de ta description |
| `/redesign luxe /tarifs` | Thème appliqué à une seule page |

## Ce que fait la commande

1. Crée une branche git `redesign/...`. Ton site actuel n'est jamais modifié en place.
2. Fait des captures d'écran avant, puis audite le site.
3. Met en place les tokens de design, puis les composants partagés, puis chaque page.
4. Vérifie l'accessibilité (WCAG 2.2 AA), le SEO (sans casser tes URL) et la conversion.
5. Vérifie la sécurité et le légal FR/UE : corrige ce qui est simple, liste le reste.
6. Build, captures après, puis un rapport avec chaque règle marquée ✅ / 🔧 / 📝.

Elle ne supprime aucune page, ne change aucune URL sans redirection, n'invente ni avis ni chiffres, et n'ajoute pas de dépendance sans le dire.

Si le skill [unslop](https://heydamir.design/unslop) est installé chez toi, `/redesign` l'utilise par défaut pour une dernière passe qui enlève le look « fait par IA » (dégradés, lueurs, emojis, espacements au hasard). `/redesign --no-unslop` la désactive. Sans unslop, cette passe est sautée.

Si le skill [Impeccable](https://impeccable.style) est installé chez toi, `/redesign` l'utilise en plus pour une passe de finition. Il n'est pas obligatoire.

## Skill inclus : regles-sites-web

Le plugin contient aussi `regles-sites-web` : des règles de design, conversion, sécurité, légal (France), SEO et qualité technique, tirées de vidéos TikTok sur le web design. Chaque vidéo est résumée et créditée dans `skills/regles-sites-web/sources.md`. Claude s'en sert dès qu'il crée, modifie ou audite un site, et `/redesign` l'applique à chaque passage.

Pour en ajouter : envoie un lien TikTok à Claude. Le script `tiktok.py` télécharge la vidéo, la transcrit et en extrait des images (il faut [uv](https://docs.astral.sh/uv/) et ffmpeg).

## Ajouter un thème

Copie `skills/redesign/themes/_template.md` en `themes/<nom>.md`, remplis-le, et `/redesign <nom>` fonctionne.

---

## English

One Claude Code command that redesigns your whole site: design system, every page, accessibility, SEO, conversion, plus a security and French/EU legal check. With or without a theme.

### Install

```
/plugin marketplace add Lutsssss/SCredesign
/plugin install redesign@scredesign
```

Or copy `skills/redesign` and `skills/regles-sites-web` into `~/.claude/skills/`.

### Use

Open Claude Code in your site's folder:

- `/redesign`: keep your brand, raise everything else
- `/redesign minimal` · `/redesign luxe` · `/redesign brutal` · `/redesign glass` · `/redesign editorial`
- `/redesign "warm bakery"`: custom theme from your description
- `/redesign luxe /pricing`: one page only

It works on a new git branch, takes before/after screenshots, keeps every URL, never invents content, and ends with a rules report (✅ done · 🔧 fixed · 📝 TODO). If the [unslop](https://heydamir.design/unslop) skill is installed, it runs an unslop pass by default to remove the AI look; `--no-unslop` turns it off. If the Impeccable skill is installed, it adds a polish pass with it. Both are optional.

The plugin also ships `regles-sites-web`, a set of design, conversion, security, French legal, SEO and technical-quality rules (in French) taken from web design TikToks, each credited in its `sources.md`. Claude uses it whenever it builds or reviews a site, and `/redesign` applies it on every run. Send Claude a TikTok link to add more (needs uv and ffmpeg).

### Add a theme

Copy `skills/redesign/themes/_template.md` to `themes/<name>.md` and fill it in.

## Credits

Guidance condensed from open-source skills by Anthropic (frontend-design, Apache-2.0), Affaan Mustafa (ecc, MIT) and Next Level Builder (ui-ux-pro-max, MIT). See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

MIT License.
