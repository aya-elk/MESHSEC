produit=http://catalogue.boutique.svc.cluster.local:8080/produit

appel() {
  echo "Client $2 vers $3"
  kubectl -n "$1" exec "$2" -c "$2" -- curl -sS --max-time 10 -w ' HTTP %{http_code}\n' "$3"
}

commande() {
  appel boutique visiteur http://commandes:8080/commande
}

direct() {
  appel boutique visiteur "$produit"
}

externe() {
  appel temoin externe "$produit"
}

preuve() {
  kubectl -n boutique logs deployment/catalogue -c istio-proxy --tail=100 | grep 'path=/produit' | tail -4
}

externe() {
  local ip
  ip=$(kubectl -n boutique get svc catalogue -o jsonpath='{.spec.clusterIP}')
  appel temoin externe "http://$ip:8080/produit"
}
