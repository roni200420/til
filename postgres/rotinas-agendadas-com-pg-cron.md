# Rotinas agendadas direto no banco com pg_cron

Para tarefas que só mexem com dados (recalcular um resumo, arquivar registros antigos, gerar pendências do dia), dá para agendar dentro do próprio Postgres com a extensão `pg_cron`, sem servidor nem fila à parte.

## Agendar

```sql
create extension if not exists pg_cron;

select cron.schedule(
  'resumo-diario',          -- nome do job
  '5 3 * * *',              -- todo dia às 03:05 (horário do servidor, em UTC)
  $$ select public.gerar_resumo_diario(); $$
);
```

A expressão é a mesma do cron do Linux: minuto, hora, dia do mês, mês, dia da semana.

## Ver o que está agendado e o que rodou

```sql
select jobid, jobname, schedule, active from cron.job;

select jobid, status, return_message, start_time, end_time
from cron.job_run_details
order by start_time desc
limit 20;
```

`cron.job_run_details` guarda o resultado de cada execução, com a mensagem de erro quando falha.

## Trocar ou remover

```sql
-- reagendar com o mesmo nome substitui o agendamento
select cron.schedule('resumo-diario', '*/30 * * * *', $$ select public.gerar_resumo_diario(); $$);

select cron.unschedule('resumo-diario');
```

## Cuidados que aprendi

- O horário é do servidor, normalmente UTC. Para "03:05 de Brasília" (UTC−3), agende `5 6 * * *`.
- Coloque a lógica numa função e agende só a chamada. Fica testável e versionada junto com as migrações.
- O `pg_cron` não roda duas instâncias do mesmo job ao mesmo tempo: se a execução anterior ainda não terminou, a próxima espera na fila. Uma rotina mais lenta que o intervalo vai acumulando atraso; o certo é aumentar o intervalo ou deixar a rotina mais leve.
- `job_run_details` cresce para sempre. Vale um job que apaga o histórico antigo.
