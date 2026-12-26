"""Diseño visual obligatorio de monstruos construibles en Roblox Studio."""
from __future__ import annotations

import re
from typing import Any

from validators import HardFail, count_words, norm

GENERIC = ("blob", "sombra con ojos", "criatura negra", "humano alto", "demonio",
           "figura encapuchada", "masa sin forma")
MATERIALS = ("plastico", "metal", "madera", "tela", "papel", "vidrio", "goma", "carton")


def design_prompt(idea: dict[str, Any]) -> str:
    return f"""Diseña SOLO la ficha visual JSON de un monstruo construible en Roblox Studio.
No escribas un guion. El objeto central debe conectar con el diseño, pero no tiene que ser literalmente el material del cuerpo: puede ser el mecanismo, el disparador o la anomalía visual.
Devuelve exactamente:
{{"name":"...","archetype":"...","body_source":"{idea["object"]}",
"silhouette":"25-200 caracteres","silhouette_signature":["rasgo medible","otro rasgo"],
"height_scale":"...","body_parts":[{{"name":"...","shape":"...","material":"plastico|metal|madera|tela|papel|vidrio|goma|carton","color":"...","animation":"..."}}],
"face_visibility":"partial|climax_full|reflection_only|hidden",
"face_rule":"...","signature_movement":"...","signature_sound":"...",
"environment_effect":"...","first_reveal":6,"final_reveal":31,
"object_interaction":"...","roblox_build_plan":["...","...","..."],
"roblox_animation_plan":["..."],"camera_plan":["encuadre vertical 9:16"],
"lighting_plan":["..."],"particle_or_vfx_plan":["..."],"production_hours":0}}
REGLAS:
- No blob, sombra genérica, demonio, humano alto ni ojos rojos genéricos.
- La silueta debe poder reconocerse en negro puro.
- Usa al menos 3 partes y 2 rasgos de silueta medibles.
- Debe haber aparición parcial antes del segundo 8.
- Si face_visibility=climax_full, la cara completa solo aparece entre 28 y 36 segundos.
- El reveal final debe ser espectacular pero durar aproximadamente 1 segundo.
- Sin sangre, gore, mutilación, asfixia ni deformación corporal.
- El movimiento debe ser exclusivo y el sonido debe proceder del material.
- Calcula production_hours de forma realista; máximo 3.
OBJETO: {idea["object"]}
LOCALIZACIÓN: {idea["location"]}
REGLA: {idea["rule"]}
PISTA: {idea["visual_clue"]}
CONSECUENCIA: {idea["consequence"]}"""


def dry_design(idea: dict[str, Any]) -> dict[str, Any]:
    source = idea["object"]
    return {
        "name": idea["monster"]["name"], "archetype": "objeto animado",
        "body_source": source,
        "silhouette": "estructura más ancha arriba, sin hombros, con tres apoyos asimétricos",
        "silhouette_signature": ["más ancho arriba", "sin hombros", "tres apoyos asimétricos"],
        "height_scale": "2x el avatar",
        "body_parts": [
            {"name": "cuerpo_del_objeto", "shape": "bloque principal", "material": "metal",
             "color": "azul oscuro", "animation": "se inclina contra la gravedad"},
            {"name": "pieza_movil", "shape": "pieza alargada", "material": "metal",
             "color": "gris frío", "animation": "gira en ángulo imposible"},
            {"name": "marca_visual", "shape": "señal rectangular", "material": "papel",
             "color": "blanco", "animation": "aparece y desaparece con la luz"},
        ],
        "face_visibility": "climax_full",
        "face_rule": "solo se ve una marca durante la aparición parcial; la cara lisa aparece 1 segundo en el clímax",
        "signature_movement": "se inclina contra la gravedad y recupera la posición de golpe",
        "signature_sound": "tres golpes secos del material, sin ritmo",
        "environment_effect": "las luces de la tienda parpadean siguiendo sus movimientos",
        "first_reveal": 6.0, "final_reveal": 31.0,
        "object_interaction": "reorganiza el objeto central y lo usa como parte de su cuerpo",
        "roblox_build_plan": ["duplicar el objeto base", "crear tres piezas articuladas", "escalar el conjunto a 2x el avatar"],
        "roblox_animation_plan": ["inclinación imposible en 0,4 segundos", "giro brusco de la pieza móvil"],
        "camera_plan": ["encuadre vertical 9:16 desde el suelo", "primer plano de la marca visual"],
        "lighting_plan": ["luz fría lateral", "parpadeo sincronizado"],
        "particle_or_vfx_plan": ["parpadeo de luces"],
        "production_hours": 1.8,
    }


def validate_monster_design(design: dict[str, Any], idea: dict[str, Any]) -> None:
    if not isinstance(design, dict):
        raise HardFail("diseño del monstruo no es un objeto")
    required = ("name", "body_source", "silhouette", "silhouette_signature", "body_parts",
                "face_visibility", "signature_movement", "signature_sound",
                "environment_effect", "first_reveal", "final_reveal",
                "object_interaction", "roblox_build_plan", "camera_plan")
    missing = [key for key in required if not design.get(key)]
    if missing:
        raise HardFail(f"diseño sin campos: {', '.join(missing)}")
    if norm(design["name"]) != norm(idea["monster"]["name"]):
        raise HardFail("nombre del diseño no coincide con el monstruo ganador")
    object_tokens = [token for token in norm(idea["object"]).split() if len(token) >= 4]
    source_text = norm(design["body_source"])
    interaction_text = norm(design.get("object_interaction", ""))
    if object_tokens and not any(token in source_text or token in interaction_text for token in object_tokens):
        raise HardFail("el diseño no está conectado al objeto mecanismo")
    if any(bad in norm(design["archetype"]) or bad in norm(design["silhouette"]) for bad in GENERIC):
        raise HardFail("silueta o arquetipo genérico")
    if len(design["silhouette_signature"]) < 2:
        raise HardFail("silueta sin firma medible")
    if len(design["body_parts"]) < 3:
        raise HardFail("monstruo con menos de tres partes")
    if not float(design["first_reveal"]) <= 8:
        raise HardFail("aparición parcial después del segundo 8")
    if not 28 <= float(design["final_reveal"]) <= 36:
        raise HardFail("reveal completo fuera de la ventana 28-36")
    if design["face_visibility"] not in {"partial", "climax_full", "reflection_only", "hidden"}:
        raise HardFail("face_visibility inválido")
    if design["face_visibility"] == "climax_full" and float(design["final_reveal"]) < 28:
        raise HardFail("cara completa antes del clímax")
    materials = " ".join(str(part.get("material", "")) for part in design["body_parts"])
    if not any(material in norm(materials) for material in MATERIALS):
        raise HardFail("partes sin materiales Roblox")
    if count_words(design["signature_movement"]) < 4:
        raise HardFail("movimiento demasiado genérico")
    if float(design.get("production_hours", 99)) > 3:
        raise HardFail("monstruo supera tres horas de producción")
    forbidden = re.compile(r"\b(sangre|gore|mutil|asfix|hueso|piel arranc|extremidad|deform)\w*", re.I)
    if forbidden.search(norm(str(design))):
        raise HardFail("diseño contiene violencia corporal")


def validate_script_uses_design(script: dict[str, Any], design: dict[str, Any]) -> None:
    movement_words = [word for word in norm(design["signature_movement"]).split() if len(word) >= 5]
    script_text = norm(script.get("script", ""))
    if movement_words and not any(word in script_text for word in movement_words[:2]):
        raise HardFail("el guion no utiliza el movimiento distintivo del monstruo")
