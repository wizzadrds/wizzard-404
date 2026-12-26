"""Biblioteca curada de premisas de Wizzard 404.

Las premisas son creadas y revisadas manualmente. El LLM no decide el concepto base;
solo desarrolla la premisa seleccionada.
"""
from __future__ import annotations
from copy import deepcopy
from typing import Any

TEMPLATES: list[dict[str, Any]] = [
    {
        "id": "w404-001-perro-sin-sombra",
        "title": "El perro que aprendió mi nombre",
        "object": "un plato de comida",
        "object_role": "mechanism",
        "custom": "en el pueblo nadie alimenta al perro callejero usando un plato",
        "rule": "Si colocas comida en el plato para alimentar al perro callejero, la sombra entra en tu casa; si usas la mano, nunca digas tu nombre",
        "monster": {"name": "El Perro sin Sombra", "behavior": "imita la voz del protagonista después de probar la comida", "voice_line": None},
        "location": "la puerta de una casa del pueblo",
        "era": "actual",
        "visual_clue": "el perro no proyecta sombra aunque la farola le ilumine directamente",
        "consequence": "una sombra aparece dentro de la casa y el perro aprende la voz del protagonista",
        "family": "reciprocidad",
        "production_note": "plato vacío, farola, sombra independiente y perro callejero",
        "script_template": {
            "title": "El perro que aprendió mi nombre",
            "duration_seconds": 40,
            "word_count": 100,
            "monster": "El Perro sin Sombra",
            "script": "En mi pueblo hay una regla sobre los perros sin sombra: nunca les pongas comida en un plato. Mi vecino dijo que, si quería alimentarlo, debía hacerlo con la mano y jamás decir mi nombre. No le hice caso. Dejé un plato en la puerta. El perro no tocó la comida, pero una sombra apareció dentro de mi casa. Entonces escuché mi nombre detrás de mí. Le di un trozo con la mano y la sombra desapareció. Pensé que estaba a salvo, hasta que el perro empezó a ladrar con mi propia voz. Mira el plato otra vez. Ahora hay dos sombras.",
            "on_screen_text": ["NO LE DES COMIDA"],
            "cta": "¿Viste cuándo apareció la primera sombra?"
        },
        "monster_design": {
            "name": "El Perro sin Sombra",
            "archetype": "animal imposible",
            "body_source": "perro callejero y sombra ausente",
            "silhouette": "perro callejero pequeño con una silueta que falta por completo bajo la farola",
            "silhouette_signature": ["cabeza inclinada", "patas inmóviles", "espacio vacío bajo el cuerpo"],
            "height_scale": "0.8 studs, tamaño de perro pequeño",
            "body_parts": [
                {"name": "collar_roto", "shape": "collar circular", "material": "metal", "color": "gris oxidado", "animation": "tintinea sin que el perro se mueva"},
                {"name": "plato_vacio", "shape": "disco bajo", "material": "metal", "color": "blanco sucio", "animation": "gira lentamente cuando aparece la sombra"},
                {"name": "sombra_ausente", "shape": "espacio recortado bajo el cuerpo", "material": "papel", "color": "negro mate", "animation": "aparece dentro de la casa al romper la regla"}
            ],
            "face_visibility": "partial",
            "face_rule": "solo se ven los ojos durante un parpadeo; nunca se muestra una cara humana",
            "signature_movement": "ladra con la voz del protagonista mientras su cabeza permanece completamente quieta",
            "signature_sound": "ladrido breve con la voz humana del protagonista",
            "environment_effect": "la sombra del plato aparece dentro de la casa y luego se duplica",
            "first_reveal": 4.0,
            "final_reveal": 31.0,
            "object_interaction": "el plato activa la sombra cuando recibe comida",
            "roblox_build_plan": ["crear perro blocky sencillo", "separar la sombra como plano independiente", "animar el plato y dos sombras"],
            "roblox_animation_plan": ["ladrido sin movimiento de cabeza", "desplazamiento de sombra al interior"],
            "camera_plan": ["encuadre vertical 9:16 en la puerta", "primer plano del plato"],
            "lighting_plan": ["farola fría lateral", "sombra falsa dentro de la casa"],
            "particle_or_vfx_plan": ["parpadeo de sombra"],
            "production_hours": 1.5
        },
        "production_template": {
            "storyboard": [
                {"scene": 1, "camera": "vertical 9:16 frente a la puerta", "visual": "Perro junto a un plato vacío; la farola no proyecta sombra.", "sound": "viento bajo", "text": "NO LE DES COMIDA"},
                {"scene": 2, "camera": "plano medio de la mano y el plato", "visual": "Wizzard deja el plato; una sombra aparece dentro de la casa.", "sound": "cuenco metálico", "text": "NO USES UN PLATO"},
                {"scene": 3, "camera": "primer plano del perro", "visual": "Wizzard alimenta al perro con la mano; la sombra desaparece.", "sound": "ladrido con voz humana", "text": "YA APRENDIÓ TU VOZ"},
                {"scene": 4, "camera": "mismo encuadre del inicio", "visual": "El perro ladra con la voz de Wizzard y aparecen dos sombras junto al plato.", "sound": "ladrido distorsionado", "text": "AHORA HAY DOS"}
            ],
            "roblox_tasks": ["montar puerta y farola", "crear perro blocky", "animar sombra independiente", "preparar plato y mano"],
            "audio_notes": "Voz Joan en tono bajo; ladrido final con la misma voz procesada.",
            "cta": "¿Viste cuándo apareció la primera sombra?"
        },
    },
    {
        "id": "w404-002-campana-hospital",
        "title": "La campana que llama a los ausentes",
        "object": "una campana de hospital",
        "object_role": "mechanism",
        "custom": "en el hospital abandonado nadie toca la campana de la habitación 12 después de medianoche",
        "rule": "Si la campana suena sola, debes esperar tres toques antes de abrir la puerta de la habitación 12",
        "monster": {"name": "La Enfermera de los Tres Toques", "behavior": "aparece cada vez más cerca en los reflejos de las ventanas", "voice_line": None},
        "location": "el hospital abandonado del pueblo",
        "era": "años 80",
        "visual_clue": "el número 12 aparece en puertas distintas mientras la campana sigue sonando",
        "consequence": "al salir del hospital, todas las ventanas muestran al protagonista todavía dentro",
        "family": "umbral",
        "production_note": "pasillo hospitalario, campana, fluorescentes y reflejos en ventanas",
    },
    {
        "id": "w404-003-fotografia",
        "title": "La foto donde sobra alguien",
        "object": "una fotografía familiar",
        "object_role": "mechanism",
        "custom": "en los años 50 cada familia guardaba una fotografía de grupo detrás del reloj de la sala",
        "rule": "Si aparece una persona de más en la fotografía, debes dejarla boca abajo antes de que marque las doce",
        "monster": {"name": "El Invitado del Retrato", "behavior": "cambia de posición dentro de las fotografías sin mover el papel", "voice_line": None},
        "location": "la casa de la familia del reloj parado",
        "era": "años 50",
        "visual_clue": "en cada corte aparece una persona nueva al fondo de la fotografía",
        "consequence": "la fotografía termina mostrando la habitación exacta donde está el protagonista",
        "family": "imitacion",
        "production_note": "fotografías intercambiables, reloj parado y cambio de fondo",
    },
    {
        "id": "w404-004-pozo",
        "title": "No respondas desde el pozo",
        "object": "un cubo de pozo",
        "object_role": "mechanism",
        "custom": "en el pueblo nadie sube el cubo del pozo después de escuchar agua aunque el pozo esté seco",
        "rule": "Si el cubo golpea tres veces la pared, debes dejarlo abajo y no responder a la voz que te llama",
        "monster": {"name": "La Voz del Fondo", "behavior": "sube por el cubo sin que el agua se mueva", "voice_line": None},
        "location": "el pozo detrás de la estación vieja",
        "era": "años 20",
        "visual_clue": "la cuerda se tensa desde abajo aunque el cubo esté vacío",
        "consequence": "la voz empieza a salir de los objetos de la casa al regresar",
        "family": "silencio",
        "production_note": "pozo, cuerda, cubo, niebla baja y voz fuera de plano",
    },
    {
        "id": "w404-005-cine",
        "title": "La película que aún no termina",
        "object": "un proyector de cine",
        "object_role": "mechanism",
        "custom": "en el cine del pueblo se apaga el proyector antes de que termine la última escena",
        "rule": "Si la película muestra una puerta que no existe, debes apagar el proyector antes de que alguien la abra",
        "monster": {"name": "El Hombre del Fotograma", "behavior": "avanza un fotograma cada vez que la luz del proyector parpadea", "voice_line": None},
        "location": "el cine abandonado de la plaza",
        "era": "años 20",
        "visual_clue": "la puerta de la película aparece también en la pared real del cine",
        "consequence": "al salir, el protagonista ve la misma puerta proyectada en todas las ventanas del pueblo",
        "family": "imitacion",
        "production_note": "proyector, película, puerta proyectada y sombras en paredes",
    },
]

def all_templates() -> list[dict[str, Any]]:
    return deepcopy(TEMPLATES)

def select_templates(limit: int = 5) -> list[dict[str, Any]]:
    return all_templates()[:1]
