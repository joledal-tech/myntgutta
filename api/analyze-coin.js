/**
 * Vercel Serverless Function: POST /api/analyze-coin
 * Supports both:
 *  - mode: "single" (default): obverse + reverse photos of 1 coin -> detailed Nordic grading & valuation JSON
 *  - mode: "batch": photo(s) of a sheet with 2–20 coins -> array of detected coins with confidence scores
 *
 * Environment variable required in Vercel Project Settings:
 *   GEMINI_API_KEY = your Google AI Studio API key
 */

const SINGLE_PROMPT = `Du er en norsk numismatiker og myntekspert. Analyser bildene av forside og/eller bakside av denne mynten og svar KUN med gyldig JSON i dette eksakte formatet:
{
  "country": "Norge",
  "denom": "1 Krone",
  "year": 1967,
  "regent": "Kong Olav V",
  "series": "Dyremyntserien (1958–1973)",
  "metal": "Koppernikkel",
  "diameter_mm": 25.0,
  "weight_g": "7,0",
  "confidence_pct": 94,
  "ai_grade": "01",
  "sheldon": "AU-50",
  "wear_notes": "Kort faglig vurdering av slitasje på hår/skjegg/krone/rand, riper eller eventuell rensing (maks 2 setninger på norsk).",
  "est_value_nok": 40,
  "value_range_nok": "25 – 60 kr",
  "melt_value_nok": "Ikke edelmetall",
  "history": "Kort, engasjerende 1-setnings historie på norsk til Junior-modus.",
  "buy_then": "Kort eksempel på hva mynten kunne kjøpe da den var ny.",
  "candidates": [
    { "label": "1 Krone 1967 (Olav V)", "denom": "1 Krone", "year": 1967, "regent": "Kong Olav V", "confidence": 94 }
  ]
}
Bruk nordisk kvalitetsskala (0, 0/01, 01, 1+, 1, 1-, 2). Hvis det er gull eller sølv, beregn realistisk smelteverdi i NOK. Vær ærlig om usikkerhet dersom årstall er utydelig og oppgi 2–3 kandidater i candidates.`;

const BATCH_PROMPT = `Du er en norsk numismatiker. Bildet (eller bildene for forside og bakside) viser flere mynter lagt ut på et ark eller bord. Identifiser HVER mynt fra øverst til venstre mot nederst til høyre. Svar KUN med gyldig JSON i dette eksakte formatet:
{
  "total_detected": 3,
  "coins": [
    {
      "position": "Rad 1 · Kol 1",
      "country": "Norge",
      "denom": "1 Krone",
      "year": 1967,
      "regent": "Kong Olav V",
      "metal": "Koppernikkel",
      "ai_grade": "01",
      "confidence_pct": 96,
      "est_value_nok": 40,
      "note": "Tydelig årstall og preg"
    }
  ]
}
Vær ærlig på confidence_pct: sett under 85 hvis årstallet er slitt eller vanskelig å lese, slik at brukeren kan dobbeltsjekke kun de usikre myntene.`;

function toInlinePart(dataUrl) {
  if (typeof dataUrl !== 'string') return null;
  const match = dataUrl.match(/^data:(image\/(?:jpeg|jpg|png|webp));base64,([A-Za-z0-9+/=]+)$/);
  if (!match) return null;
  if (match[2].length > 5_000_000) return null;
  return {
    inline_data: {
      mime_type: match[1] === 'image/jpg' ? 'image/jpeg' : match[1],
      data: match[2]
    }
  };
}

export default async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

  if (req.method === 'OPTIONS') {
    return res.status(204).end();
  }

  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Kun POST er støttet.' });
  }

  const apiKey = process.env.GEMINI_API_KEY;
  if (!apiKey) {
    return res.status(503).json({ error: 'GEMINI_API_KEY mangler i serveroppsettet.' });
  }

  try {
    const body = typeof req.body === 'string' ? JSON.parse(req.body) : (req.body || {});
    const mode = body.mode === 'batch' ? 'batch' : 'single';
    const parts = [{ text: mode === 'batch' ? BATCH_PROMPT : SINGLE_PROMPT }];
    if (mode === 'single' && typeof body.edgeNote === 'string' && body.edgeNote.trim()) {
      parts.push({ text: 'Brukerens observasjon av myntens rand: ' + body.edgeNote.trim().slice(0, 140) });
    }
    const obvPart = toInlinePart(body.obverse);
    const revPart = toInlinePart(body.reverse);
    if (obvPart) parts.push(obvPart);
    if (revPart) parts.push(revPart);

    if (!obvPart && !revPart) {
      return res.status(400).json({ error: 'Send minst ett bilde (forside eller bakside).' });
    }

    const model = process.env.GEMINI_MODEL || 'gemini-2.5-flash';
    const endpoint = `https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:generateContent?key=${encodeURIComponent(apiKey)}`;

    const upstream = await fetch(endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        contents: [{ parts }],
        generationConfig: {
          responseMimeType: 'application/json',
          temperature: 0.2
        }
      })
    });

    if (!upstream.ok) {
      const detail = await upstream.text();
      return res.status(502).json({ error: `Gemini API-feil (${upstream.status})`, detail: detail.slice(0, 300) });
    }

    const raw = await upstream.json();
    const text = raw?.candidates?.[0]?.content?.parts?.[0]?.text;
    if (!text) {
      return res.status(502).json({ error: 'Tomt svar fra Gemini.' });
    }

    const parsed = JSON.parse(text);
    return res.status(200).json(parsed);
  } catch (err) {
    return res.status(500).json({ error: 'Intern feil under AI-analyse', message: err.message });
  }
}
