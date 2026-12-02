CREATE TABLE IF NOT EXISTS public.mi_espanol_v11_state (
 id text PRIMARY KEY, payload jsonb NOT NULL, revision bigint NOT NULL DEFAULT 0,
 updated_at timestamptz NOT NULL DEFAULT now()
);
ALTER TABLE public.mi_espanol_v11_state ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.mi_espanol_v11_state FROM anon, authenticated;
