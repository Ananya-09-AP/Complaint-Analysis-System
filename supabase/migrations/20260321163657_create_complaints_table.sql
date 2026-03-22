/*
  # Create complaints analysis system

  1. New Tables
    - `complaints`
      - `id` (uuid, primary key)
      - `complaint_text` (text) - The complaint content
      - `customer_name` (text) - Name of the person submitting complaint
      - `customer_email` (text) - Email of the customer
      - `sentiment` (text) - Categorized as positive, negative, or neutral
      - `risk_level` (text) - Categorized as high, medium, or low
      - `confidence_score` (numeric) - Confidence of the analysis (0-1)
      - `keywords` (text[]) - Extracted keywords from complaint
      - `created_at` (timestamptz) - When complaint was submitted
      - `updated_at` (timestamptz) - Last update timestamp
      
  2. Security
    - Enable RLS on `complaints` table
    - Add policy for public insert (anyone can submit complaints)
    - Add policy for public read (anyone can view complaints for demo purposes)
*/

CREATE TABLE IF NOT EXISTS complaints (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  complaint_text text NOT NULL,
  customer_name text NOT NULL,
  customer_email text NOT NULL,
  sentiment text NOT NULL CHECK (sentiment IN ('positive', 'negative', 'neutral')),
  risk_level text NOT NULL CHECK (risk_level IN ('high', 'medium', 'low')),
  confidence_score numeric DEFAULT 0.0,
  keywords text[] DEFAULT '{}',
  created_at timestamptz DEFAULT now(),
  updated_at timestamptz DEFAULT now()
);

ALTER TABLE complaints ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Allow public to insert complaints"
  ON complaints
  FOR INSERT
  TO anon
  WITH CHECK (true);

CREATE POLICY "Allow public to view complaints"
  ON complaints
  FOR SELECT
  TO anon
  USING (true);

CREATE POLICY "Allow public to update complaints"
  ON complaints
  FOR UPDATE
  TO anon
  USING (true)
  WITH CHECK (true);

CREATE INDEX IF NOT EXISTS idx_complaints_sentiment ON complaints(sentiment);
CREATE INDEX IF NOT EXISTS idx_complaints_risk_level ON complaints(risk_level);
CREATE INDEX IF NOT EXISTS idx_complaints_created_at ON complaints(created_at DESC);