# Convert Supervisor options to a v3 agent configuration.
# Legacy tunnels are retained for dynamic TCP URLs and compatibility with /api/tunnels.
def nonempty: type == "string" and (test("\\S"));
def supplied: type == "string" and length > 0;
def good_name: type == "string" and test("^[A-Za-z0-9][A-Za-z0-9_.-]*$");
def port_number:
  (tonumber? // 0) as $p | $p >= 1 and $p <= 65535 and ($p|floor) == $p;
def upstream:
  tostring | if test("^[0-9]+$") then
    if port_number then "172.30.32.1:" + . else error("invalid upstream port") end
  elif test("[[:cntrl:][:space:]]") or (nonempty | not) then error("invalid upstream address")
  else . end;
def validate_tunnel:
  if (.name | good_name | not) then error("invalid tunnel name")
  elif (.proto != "tcp" and .proto != "http" and .proto != "tls") then error("unsupported tunnel protocol")
  elif (.addr | type != "string" and type != "number") then error("missing tunnel address")
  elif (.remote_addr | supplied) and .proto != "tcp" then error("remote_addr is only valid for TCP")
  elif (.auth | supplied) and .proto != "http" then error("HTTP basic authentication is only valid for HTTP")
  elif (.auth | supplied) and (.auth | test("^[^:]+:.{8,}$") | not) then error("HTTP auth must be username:password (at least 8 password characters)")
  elif (.inspect != null and (.inspect | type) != "boolean") then error("inspect must be a boolean")
  else . end;
def tunnel_config:
  validate_tunnel |
  {proto, addr: (.addr | upstream)}
  + (if (.metadata | supplied) then {metadata} else {} end)
  + (if .proto == "tcp" and (.remote_addr | supplied) then {remote_addr} else {} end)
  + (if .proto == "http" and (.auth | supplied) then {basic_auth: [.auth]} else {} end)
  + (if .proto == "http" and .inspect != null then {inspect} else {} end);
def endpoint_config:
  if (.name | good_name | not) then error("invalid endpoint name")
  elif (.url | type != "string") or (.url | test("^(https?|tcp|tls)://[^\\s]+$") | not) then error("endpoint needs an explicit http(s)://, tcp:// or tls:// URL")
  elif (.upstream | type != "string" and type != "number") then error("endpoint needs an upstream address")
  elif ((.binding // "public") != "public" and (.binding // "public") != "internal") then error("invalid endpoint binding")
  else
    {name, url, upstream: {url: (.upstream | upstream)}, bindings: [(.binding // "public")]}
    + (if (.metadata | supplied) then {metadata} else {} end)
    + (if (.description | supplied) then {description} else {} end)
  end;

(.tunnels // []) as $t |
(.endpoints // []) as $e |
(.region // "auto") as $region |
(.log_level // "info") as $level |
if (.auth_token | nonempty | not) then error("auth_token is required")
elif ($t|type) != "array" or ($e|type) != "array" then error("tunnels and endpoints must be lists")
elif ($t|length) + ($e|length) == 0 then error("configure at least one tunnel or endpoint")
elif (["auto","us","eu","ap","au","sa","jp","in"]|index($region)) == null then error("invalid region")
elif (["crit","warn","error","info","debug"]|index($level)) == null then error("invalid log_level")
elif ([$t[].name, $e[].name] | length != (unique|length)) then error("tunnel and endpoint names must be unique")
else
  {
    version: "3",
    agent: ({
      authtoken: .auth_token,
      log: "stdout",
      log_level: $level,
      web_addr: "0.0.0.0:4040",
      update_check: false
    } + if $region == "auto" then {} else {connect_url: ("connect." + $region + ".ngrok-agent.com:443")} end)
  }
  + (if ($t|length) > 0 then {tunnels: ($t | map({key: .name, value: tunnel_config}) | from_entries)} else {} end)
  + (if ($e|length) > 0 then {endpoints: ($e|map(endpoint_config))} else {} end)
end
