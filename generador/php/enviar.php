<?php
// Envío de los formularios de studioemprende.com (contacto, portada, partners, landings y descarga de guías).
// Comprueba el captcha de Cloudflare Turnstile en el servidor antes de enviar nada.
// La clave secreta NO está en el repositorio: el despliegue la escribe en _config.php desde un secreto de GitHub.
header('X-Robots-Tag: noindex');
header('Cache-Control: no-store');
date_default_timezone_set('Europe/Madrid');
const DOM = 'https://studioemprende.com';
const DESTINO = 'info@studioemprende.com';
const COPIA = 'socialstudioemprende@gmail.com';
const CRM_LEADS = 'https://crm.forgenex.com/api/v1/op/leads.crear';
const BREVO_GUIA = 'https://eb3e1314.sibforms.com/serve/MUIFAMdw3qIhp9c2iTigkpd39NskZ7GrXJ58_MDLag9Fx8wmcGOq-Ywh3cByLvLl5ck8GGD6eHGLBrKh_ZYMGxDDD9KBsnTl3Isg5I7oAQmwIdnrVkRMh_0yYMBQF_uiLBfol6FSHM9XxKw-5mi1JWtj6LyoZwNMNnb2gcko-YIH3jkx8Bm0rMr5Uug6vmCUkjog7O_JW6Ti3chr0A==';

$tipo = (string)($_POST['tipo'] ?? '');
$json = ($tipo === 'guia' || $tipo === 'guia-negocio');
const GUIA_NEGOCIO = DOM . '/descargas/primeros-pasos-para-montar-tu-negocio.pdf';
function fin($ok, $msg = '', $codigo = 200, $extra = []) {
    global $json;
    if ($json) { http_response_code($codigo); header('Content-Type: application/json; charset=utf-8'); echo json_encode(['ok' => $ok, 'msg' => $msg] + $extra); exit; }
    if ($ok) { header('Location: ' . DOM . '/gracias', true, 303); exit; }
    http_response_code($codigo); header('Content-Type: text/html; charset=utf-8');
    echo '<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>No se ha podido enviar</title>'
       . '<body style="font-family:system-ui,sans-serif;max-width:560px;margin:80px auto;padding:0 20px;color:#1C1C1E"><h1 style="font-weight:500">No se ha podido enviar</h1><p>'
       . htmlspecialchars($msg) . '</p><p><a href="javascript:history.back()" style="color:#7A2638">Volver al formulario</a> · <a href="https://wa.me/34601869668" style="color:#7A2638">Escribirnos por WhatsApp</a></p></body></html>';
    exit;
}
function campo($k, $max = 200) { $v = trim((string)($_POST[$k] ?? '')); $v = str_replace(["\r", "\0"], '', $v); return mb_substr($v, 0, $max); }
function linea($v) { return trim(preg_replace('/[\r\n]+/', ' ', $v)); }

if ($_SERVER['REQUEST_METHOD'] !== 'POST') { fin(false, 'Método no permitido.', 405); }
$cfg = @include __DIR__ . '/_config.php';
$secreto = is_array($cfg) ? (string)($cfg['turnstile'] ?? '') : '';
if ($secreto === '') { fin(false, 'El formulario no está disponible en este momento. Escríbenos a ' . DESTINO . '.', 503); }

// Trampas para robots
if (campo('_honey') !== '' || campo('website') !== '' || campo('email_address_check') !== '') { fin(true); }

// Captcha
$token = campo('cf-turnstile-response', 2100);
if ($token === '') { fin(false, 'Marca la comprobación de seguridad antes de enviar.', 400); }
$ip = $_SERVER['HTTP_CF_CONNECTING_IP'] ?? ($_SERVER['REMOTE_ADDR'] ?? '');
$ctx = stream_context_create(['http' => ['method' => 'POST', 'timeout' => 8, 'header' => "Content-Type: application/x-www-form-urlencoded\r\n",
    'content' => http_build_query(['secret' => $secreto, 'response' => $token, 'remoteip' => $ip])]]);
$r = @file_get_contents('https://challenges.cloudflare.com/turnstile/v0/siteverify', false, $ctx);
$v = $r ? json_decode($r, true) : null;
if (!is_array($v) || empty($v['success'])) { fin(false, 'No hemos podido verificar la comprobación de seguridad. Recarga la página e inténtalo de nuevo.', 400); }

$nombre = linea(campo('nombre', 80) ?: campo('NOMBRE', 80));
$email = linea(campo('email', 120) ?: campo('EMAIL', 120));
$telefono = linea(campo('telefono', 20));
$telOk = preg_match('/^\+?\d{9,15}$/', preg_replace('/[\s().-]/', '', $telefono)) === 1;
$emailOk = filter_var($email, FILTER_VALIDATE_EMAIL) !== false;
// El formulario corto pide nombre y teléfono; si se escribe un correo, tiene que ser correcto
if ($nombre === '') { fin(false, 'Escribe tu nombre.', 400); }
if ($email !== '' && !$emailOk) { fin(false, 'Revisa el correo: no parece correcto.', 400); }
if (!$emailOk && !$telOk) { fin(false, 'Escribe un teléfono de al menos 9 cifras.', 400); }
if ($json && !$emailOk) { fin(false, 'Revisa el nombre y el correo.', 400); }
if ($tipo === 'guia-negocio' && !$telOk) { fin(false, 'Escribe un teléfono de al menos 9 cifras.', 400); }

// ---- Descarga de guía: se pasa a Brevo, que guarda el contacto y envía el correo ----
if ($tipo === 'guia') {
    $d = ['NOMBRE' => $nombre, 'EMAIL' => $email, 'OPT_IN' => '1', 'locale' => 'es', 'html_type' => 'simple', 'email_address_check' => ''];
    $tel = preg_replace('/\D/', '', campo('SMS', 20));
    if (preg_match('/^[6789]\d{8}$/', $tel)) { $d['SMS'] = $tel; $d['SMS__COUNTRY_CODE'] = '+34'; }
    $ctx = stream_context_create(['http' => ['method' => 'POST', 'timeout' => 10, 'ignore_errors' => true,
        'header' => "Content-Type: application/x-www-form-urlencoded\r\n", 'content' => http_build_query($d)]]);
    $r = @file_get_contents(BREVO_GUIA, false, $ctx);
    $estado = 0; foreach (($http_response_header ?? []) as $h) { if (preg_match('#^HTTP/\S+ (\d+)#', $h, $m)) { $estado = (int)$m[1]; } }
    if ($r === false || $estado >= 400) { fin(false, 'No se ha podido enviar. Inténtalo de nuevo en un momento.', 502); }
    fin(true);
}

// ---- Formularios de contacto ----
if (empty($_POST['privacidad'])) { fin(false, 'Tienes que aceptar la política de privacidad.', 400); }
$msg = campo('mensaje', 2000);
if (preg_match_all('#https?://|www\.#i', $msg) > 1) { fin(false, 'Por seguridad, no incluyas más de un enlace en el mensaje.', 400); }
if (preg_match('/[\x{0400}-\x{04FF}\x{4E00}-\x{9FFF}]/u', $msg)) { fin(false, 'Escribe el mensaje en español o inglés.', 400); }
foreach (['viagra', 'casino', 'crypto', 'bitcoin', 'forex', 'seo services', 'backlinks', 'porn', 'betting', 'bit.ly'] as $p) { if (stripos($msg, $p) !== false) { fin(true); } }

$asunto = linea(campo('_subject', 120)) ?: ($tipo === 'guia-negocio' ? 'Guía de primeros pasos descargada' : 'Nuevo contacto desde studioemprende.com');
$opciones = ['negocio' => 'Montar mi negocio', 'agencia' => 'Crear mi agencia', 'app' => 'Publicar mi aplicación', 'software' => 'Publicar mi software', 'formacion' => 'Formarme', 'revision' => 'Revisar mi empresa', 'partner' => 'Colaborar como partner', 'otra' => 'Otra consulta'];
$etiquetas = ['nombre' => 'Nombre', 'email' => 'Email', 'telefono' => 'Teléfono', 'empresa' => 'Empresa', 'etapa' => 'En qué punto está', 'punto' => 'En qué punto está',
    'servicio' => 'Servicio', 'funcion' => 'Función', 'origen' => 'Origen', 'viene_de' => 'Viene de', 'mensaje' => 'Mensaje'];
$cuerpo = '';
foreach ($_POST as $k => $val) {
    if ($k[0] === '_' || in_array($k, ['cf-turnstile-response', 'website', 'privacidad', 'tipo'], true) || is_array($val)) { continue; }
    $val = campo($k, $k === 'mensaje' ? 2000 : 200); if ($val === '') { continue; }
    if ($k === 'servicio') { $val = $opciones[$val] ?? $val; }
    $cuerpo .= ($etiquetas[$k] ?? ucfirst(preg_replace('/[^a-z0-9_ ]/i', '', $k))) . ': ' . ($k === 'mensaje' ? "\n" . $val : linea($val)) . "\n";
}
$cuerpo .= "\nPágina: " . linea(mb_substr((string)($_SERVER['HTTP_REFERER'] ?? ''), 0, 200)) . "\nFecha: " . date('d/m/Y H:i') . "\n";
$cab = "From: Studio Emprende <" . DESTINO . ">" . ($emailOk ? "\r\nReply-To: " . $email : '') . "\r\nCc: " . COPIA . "\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit";
$ok = @mail(DESTINO, '=?UTF-8?B?' . base64_encode($asunto . ': ' . $nombre) . '?=', $cuerpo, $cab, '-f' . DESTINO);

// ---- Alta en el CRM (ForgeNEX, entrada de leads) ----
// La clave solo permite crear leads y la escribe el despliegue en _config.php. Sin clave, este paso se salta.
// Va después del correo: si el CRM falla, el contacto no se pierde y llega un aviso a DESTINO.
function crm_lead($clave, $lead) {
    $ctx = stream_context_create(['http' => ['method' => 'POST', 'timeout' => 8, 'ignore_errors' => true, 'follow_location' => 0,
        'header' => "Content-Type: application/json\r\nAuthorization: Bearer " . $clave . "\r\nIdempotency-Key: se-" . bin2hex(random_bytes(12)) . "\r\n",
        'content' => json_encode($lead, JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE)]]);
    $r = @file_get_contents(CRM_LEADS, false, $ctx);
    $estado = 0; foreach (($http_response_header ?? []) as $h) { if (preg_match('#^HTTP/\S+ (\d+)#', $h, $m)) { $estado = (int)$m[1]; } }
    if ($estado >= 200 && $estado < 300) { return ''; }
    return $estado ? 'HTTP ' . $estado . ' ' . linea(mb_substr((string)$r, 0, 400)) : 'sin respuesta';
}
$claveCrm = (string)($cfg['crm_leads'] ?? '');
$crm = 'sin CRM';
if (preg_match('/^crm_[A-Za-z0-9_\-]{10,}$/', $claveCrm)) {
    $pagina = strtok(linea((string)($_SERVER['HTTP_REFERER'] ?? '')), '?#');
    if (!is_string($pagina) || strpos($pagina, DOM) !== 0) { $pagina = DOM . '/'; }
    $detalle = $msg;
    foreach (['etapa', 'punto', 'funcion', 'origen', 'viene_de'] as $k) { $x = linea(campo($k)); if ($x !== '') { $detalle .= "\n" . $etiquetas[$k] . ': ' . $x; } }
    $servicio = linea(campo('servicio'));
    $lead = ['nombre' => $nombre, 'mensaje' => trim($detalle) !== '' ? trim($detalle) : 'Solicita que le llamemos.',
        'origen' => 'web:studioemprende', 'asunto' => $asunto, 'url' => $pagina,
        'consentimiento' => ['aceptado' => true, 'texto' => 'He leído y acepto la política de privacidad.', 'version' => 'studioemprende-2026-12'],
        'ip' => $ip, 'user_agent' => substr((string)($_SERVER['HTTP_USER_AGENT'] ?? ''), 0, 300)];
    if ($emailOk) { $lead['email'] = $email; }
    if ($telOk) { $lead['telefono'] = $telefono; }
    if ($servicio !== '') { $lead['servicio'] = $opciones[$servicio] ?? $servicio; }
    if (($x = linea(campo('empresa', 120))) !== '') { $lead['empresa'] = $x; }
    foreach (['source', 'medium', 'campaign', 'content'] as $k) { $x = linea(campo('utm_' . $k, 100)); if ($x !== '') { $lead['utm'][$k] = $x; } }
    $error = crm_lead($claveCrm, $lead);
    $crm = $error === '' ? 'en el CRM' : 'NO está en el CRM';
    if ($error !== '') {
        @mail(DESTINO, '=?UTF-8?B?' . base64_encode('[Aviso] Un contacto de la web no ha entrado en el CRM: ' . $nombre) . '?=',
            "Añádelo a mano al CRM.\n\n" . $cuerpo . "\nRespuesta del CRM: " . $error . "\n",
            "From: Studio Emprende <" . DESTINO . ">\r\nCc: " . COPIA . "\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit", '-f' . DESTINO);
    }
}

// Copia de seguridad en el servidor, fuera de la carpeta pública si se puede
$dir = dirname(__DIR__) . '/registros-contacto';
if (!is_dir($dir) && !@mkdir($dir, 0750)) { $dir = __DIR__ . '/_registros'; }
if (!is_dir($dir)) { @mkdir($dir, 0750); }
if (strpos($dir, '/_registros') !== false && !file_exists($dir . '/.htaccess')) { @file_put_contents($dir . '/.htaccess', "Require all denied\nDeny from all\n"); }
$guardado = false;
if ($h = @fopen($dir . '/contactos-' . date('Y') . '.csv', 'a')) { flock($h, LOCK_EX); $guardado = fputcsv($h, [date('c'), $asunto, $nombre, $email, campo('telefono', 20), campo('empresa', 120), linea(($tipo === 'guia-negocio' ? '[Guía] ' : '') . ($opciones[campo('servicio')] ?? campo('servicio')) . ' ' . $msg), $ok ? 'enviado' : 'NO ENVIADO', $crm]) !== false; flock($h, LOCK_UN); fclose($h); }
if (!$ok && !$guardado) { fin(false, 'No se ha podido enviar el mensaje. Escríbenos a ' . DESTINO . ' o por WhatsApp.', 500); }

if ($emailOk) {
    $guia = $tipo === 'guia-negocio';
    @mail($email, '=?UTF-8?B?' . base64_encode($guia ? 'Tu guía: los primeros pasos para montar tu negocio' : 'Hemos recibido tu mensaje · Studio Emprende') . '?=',
        "Hola, " . $nombre . ":\n\n" . ($guia ? "Aquí tienes la guía que has pedido:\n" . GUIA_NEGOCIO . "\n\nSi quieres comentarnos tu idea, responde a este correo o escríbenos por WhatsApp al 601 86 96 68."
            : "Hemos recibido tu mensaje en Studio Emprende. Te respondemos en menos de 24 horas laborables.\nSi es urgente, escríbenos por WhatsApp al 601 86 96 68.") . "\n\nStudio Emprende\n" . DOM . "\n",
        "From: Studio Emprende <" . DESTINO . ">\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit", '-f' . DESTINO);
}
fin(true, '', 200, $tipo === 'guia-negocio' ? ['url' => GUIA_NEGOCIO] : []);
