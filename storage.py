import streamlit as st
import psycopg
from psycopg.types.json import Jsonb
from school import fresh

def connect():
 c=st.secrets['postgres'];return psycopg.connect(host=c['host'],port=int(c.get('port',5432)),dbname=c.get('dbname','postgres'),user=c['user'],password=c['password'],sslmode='require',connect_timeout=10)
def load():
 with connect() as c:
  c.execute('INSERT INTO public.mi_espanol_v11_state (id,payload) VALUES (%s,%s) ON CONFLICT DO NOTHING',('personal',Jsonb(fresh())))
  return c.execute('SELECT payload,revision FROM public.mi_espanol_v11_state WHERE id=%s',('personal',)).fetchone()
def save(s,revision):
 with connect() as c:
  r=c.execute('UPDATE public.mi_espanol_v11_state SET payload=%s,revision=revision+1,updated_at=now() WHERE id=%s AND revision=%s RETURNING revision',(Jsonb(s),'personal',revision)).fetchone()
  if not r:raise RuntimeError('Une autre session a modifié la progression. Rechargez la page.')
  return r[0]
