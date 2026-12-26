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
        "rule": "Si quieres alimentar al perro callejero, debes hacerlo con la mano y nunca decir tu nombre",
        "monster": {"name": "El Perro sin Sombra", "behavior": "imita la voz del protagonista después de probar la comida", "voice_line": None},
        "location": "la puerta de una casa del pueblo",
        "era": "actual",
        "visual_clue": "el perro no proyecta sombra aunque la farola le ilumine directamente",
        "consequence": "una sombra aparece dentro de la casa y el perro aprende la voz del protagonista",
        "family": "reciprocidad",
        "production_note": "plato vacío, farola, sombra independiente y perro callejero",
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
    return all_templates()[:limit]
