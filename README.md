# Equinix CloudEvents

Equinix published [CloudEvent](https://cloudevents.io/) Types

Definitive "source of truth" for the Equinix Network Observability event data formats

## CloudEvents SLO

<!-- SLO_CATEGORY -->
<table>
<tr>
<th>Category Code</th><th>Reporting Interval</th><th>Reporting Latency Max</th><th>Stream Latency Max</th><th>Original Data Retention</th><th>Hourly Aggregation Retention</th><th>Daily Aggregation Retention</th></tr>
<tr id='purple_metric_slo'>
<td><span style='color:purple'>PURPLE_METRIC_SLO</span></td><td>PT300S</td><td>PT720S</td><td>PT60S</td><td>P90D</td><td>P1Y</td><td>P2Y</td></tr>
<tr id='brown_metric_slo'>
<td><span style='color:brown'>BROWN_METRIC_SLO</span></td><td>PT300S</td><td>PT390S</td><td>PT60S</td><td>P90D</td><td>P1Y</td><td>P2Y</td></tr>
<tr id='blue_metric_slo'>
<td><span style='color:blue'>BLUE_METRIC_SLO</span></td><td>PT300S</td><td>PT1S</td><td>PT60S</td><td>P90D</td><td>P1Y</td><td>P2Y</td></tr>
<tr id='purple_event_slo'>
<td><span style='color:purple'>PURPLE_EVENT_SLO</span></td><td>-</td><td>PT480S</td><td>PT60S</td><td>P1Y</td><td>-</td><td>-</td></tr>
<tr id='brown_event_slo'>
<td><span style='color:brown'>BROWN_EVENT_SLO</span></td><td>-</td><td>PT3S</td><td>PT60S</td><td>P1Y</td><td>-</td><td>-</td></tr>
<tr id='blue_event_slo'>
<td><span style='color:blue'>BLUE_EVENT_SLO</span></td><td>-</td><td>PT1S</td><td>PT60S</td><td>P1Y</td><td>-</td><td>-</td></tr>
<tr id='blue_alert_slo'>
<td><span style='color:blue'>BLUE_ALERT_SLO</span></td><td>-</td><td>PT1S</td><td>PT60S</td><td>P1Y</td><td>-</td><td>-</td></tr>
</table>

<!-- SLO_CATEGORY_END -->

- **Reporting Interval** 
The interval at which a given metric is collected
- **Reporting Latency Max** 
The maximum latency between the time a event or metric is collected and the time it becomes available for streaming or querying 
- **Stream Latency Max** 
The maximum latency for streaming a metric or event to the configured sink  destination via the stream subscription. If the streaming attempts fails, it will be retired until this latency threshold expries. 
- **Original Data Retention** 
The duration for which the original, unaggregated data remians available for querying
- **1 Hour Aggregation Retention*** 
The duration for which data aggregated at a 1-hour interval remains available for retrieval.
- **1 Day Aggregation Retention*** 
The duration for which data aggregated at a 1-day interval remains available for retrieval.



## CloudEvents in this repository

The following data payloads are the supported events and formats for Equinix Network Observability

<!-- CATALOG_GENERATION_START -->
### Contents

- [Equinix Access Manager](#equinix-access-manager)
- [Equinix Cross Connect](#equinix-cross-connect)
- [Equinix Fabric](#equinix-fabric)
- [Equinix Iam](#equinix-iam)
- [Equinix Identity](#equinix-identity)
- [Equinix Network](#equinix-network)
- [Equinix Network Edge](#equinix-network-edge)
- [Equinix Resource Manager](#equinix-resource-manager)

---
### Equinix Access Manager
<details>
<summary><b>Schemas</b> (1)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>DataSchema</th>
		<th>Data Type</th>
	</tr>
	<tr>
		<td>Role Assignment</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/access_manager/v2/RoleAssignmentEvent.json'>JSON</a></td>
		<td><code>equinix.access_manager.v2.RoleAssignmentEvent</code></td>
	</tr>
</table>

</details>

<details>
<summary><b>Events</b> (2)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>Cloud Event Types</th>
		<th>Description</th>
		<th>Release Status</th>
		<th>SLO Category</th>
	</tr>
	<tr>
		<td>Role Assignment</td>
		<td>equinix.access_manager.user.role.added</td>
		<td>Role assignment event</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Role Assignment</td>
		<td>equinix.access_manager.user.role.removed</td>
		<td>Role unassignment event</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
</table>

</details>




---
### Equinix Cross Connect
<details>
<summary><b>Schemas</b> (1)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>DataSchema</th>
		<th>Data Type</th>
	</tr>
	<tr>
		<td>Cross Connect</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/cross_connect/v2/cross_connect/CrossConnectEventData.json'>JSON</a></td>
		<td><code>equinix.cross_connect.v2.CrossConnectEventData</code></td>
	</tr>
</table>

</details>

<details>
<summary><b>Events</b> (8)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>Cloud Event Types</th>
		<th>Description</th>
		<th>Release Status</th>
		<th>SLO Category</th>
	</tr>
	<tr>
		<td>Cross Connect</td>
		<td>equinix.fabric.cross_connect.state.cancelled</td>
		<td>Cross Connect state changed to cancelled</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Cross Connect</td>
		<td>equinix.fabric.cross_connect.state.deprovisioned</td>
		<td>Cross Connect state changed to deprovisioned</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Cross Connect</td>
		<td>equinix.fabric.cross_connect.state.deprovisioning</td>
		<td>Cross Connect state changed to deprovisioning</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Cross Connect</td>
		<td>equinix.fabric.cross_connect.state.failed</td>
		<td>Cross Connect state changed to failed</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Cross Connect</td>
		<td>equinix.fabric.cross_connect.state.pending</td>
		<td>Cross Connect state changed to pending</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Cross Connect</td>
		<td>equinix.fabric.cross_connect.state.pending_action</td>
		<td>Cross Connect state changed to pending action</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Cross Connect</td>
		<td>equinix.fabric.cross_connect.state.provisioned</td>
		<td>Cross Connect state changed to provisioned</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Cross Connect</td>
		<td>equinix.fabric.cross_connect.state.provisioning</td>
		<td>Cross Connect state changed to provisioning</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
</table>

</details>




---
### Equinix Fabric
<details>
<summary><b>Schemas</b> (54)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>DataSchema</th>
		<th>Data Type</th>
	</tr>
	<tr>
		<td>App Connect</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/application_connect/AppConnectMetric.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.AppConnectMetric</code></td>
	</tr>
	<tr>
		<td>App Domain</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/application_connect/AppDomainEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.AppDomainEventData</code></td>
	</tr>
	<tr>
		<td>App Link</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/application_connect/AppLinkEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.AppLinkEventData</code></td>
	</tr>
	<tr>
		<td>App Link App Domain</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/application_connect/AppLinkAppDomainEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.AppLinkAppDomainEventData</code></td>
	</tr>
	<tr>
		<td>App Link App Processor</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/application_connect/AppLinkAppProcessorEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.AppLinkAppProcessorEventData</code></td>
	</tr>
	<tr>
		<td>App Link App Service</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/application_connect/AppLinkAppServiceEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.AppLinkAppServiceEventData</code></td>
	</tr>
	<tr>
		<td>App Processor</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/application_connect/AppProcessorEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.AppProcessorEventData</code></td>
	</tr>
	<tr>
		<td>App Service</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/application_connect/AppServiceEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.AppServiceEventData</code></td>
	</tr>
	<tr>
		<td>App Subscription</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/application_connect/AppSubscriptionEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.AppSubscriptionEventData</code></td>
	</tr>
	<tr>
		<td>Asn</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/internet_access/AsnEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.AsnEventData</code></td>
	</tr>
	<tr>
		<td>Company Profile</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/company_profile/CompanyProfileEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.CompanyProfileEventData</code></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/connection/ConnectionEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.ConnectionEventData</code></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/connection/ConnectionMetric.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.ConnectionMetric</code></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/connection/ConnectionMetricAlert.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.ConnectionMetricAlert</code></td>
	</tr>
	<tr>
		<td>Connection Bgpipv4 Session</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/connection/ConnectionBgpipv4SessionEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.ConnectionBgpipv4SessionEventData</code></td>
	</tr>
	<tr>
		<td>Connection Bgpipv6 Session</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/connection/ConnectionBgpipv6SessionEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.ConnectionBgpipv6SessionEventData</code></td>
	</tr>
	<tr>
		<td>Connection Maintenance</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/maintenance_service/ConnectionMaintenanceEventData.json'>JSON</a></td>
		<td><code>equinix.maintenance_service.v2.ConnectionMaintenanceEvent</code></td>
	</tr>
	<tr>
		<td>Connection Route Aggregation</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/connection/ConnectionRouteAggregationEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.ConnectionRouteAggregationEventData</code></td>
	</tr>
	<tr>
		<td>Connection Route Filter</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/connection/ConnectionRouteFilterEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.ConnectionRouteFilterEventData</code></td>
	</tr>
	<tr>
		<td>Connection Routing Protocol</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/connection/ConnectionRoutingProtocolEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.ConnectionRoutingProtocolEventData</code></td>
	</tr>
	<tr>
		<td>Interconnect</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/interconnect/InterconnectEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.InterconnectEventData</code></td>
	</tr>
	<tr>
		<td>Internet Access</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/internet_access/InternetAccessEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.InternetAccessEventData</code></td>
	</tr>
	<tr>
		<td>Internet Exchange</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/internet_exchange/InternetExchangeEventData.json'>JSON</a></td>
		<td><code>equinix.internet_exchange.v2.InternetExchangeEventData</code></td>
	</tr>
	<tr>
		<td>Ip Block</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/internet_access/IpBlockEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.IpBlockEventData</code></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/AppConnectMetricAlert.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.AppConnectMetricAlert</code></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/metro/MetroMetric.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.MetroMetric</code></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/metro/MetroMetricAlert.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.MetroMetricAlert</code></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/metro/MetroLatencyAlert.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.MetroLatencyAlert</code></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/metro/MetroLatencyMetric.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.MetroLatencyMetric</code></td>
	</tr>
	<tr>
		<td>Network</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/network/NetworkEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.NetworkEventData</code></td>
	</tr>
	<tr>
		<td>Optical Connect</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/optical_connect/OpticalConnectEventData.json'>JSON</a></td>
		<td><code>equinix.optical_connect.v2.OpticalConnectEventData</code></td>
	</tr>
	<tr>
		<td>Phyiscal Port</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/port/PhysicalPortMetric.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.PhysicalPortMetric</code></td>
	</tr>
	<tr>
		<td>Physical Port</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/port/PhysicalPortEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.PhysicalPortEventData</code></td>
	</tr>
	<tr>
		<td>Physical Port</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/port/PhysicalPortMetricAlert.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.PhysicalPortMetricAlert</code></td>
	</tr>
	<tr>
		<td>Port</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/port/PortEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.PortEventData</code></td>
	</tr>
	<tr>
		<td>Port</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/port/PortMetric.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.PortMetric</code></td>
	</tr>
	<tr>
		<td>Port</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/port/PortMetricAlert.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.PortMetricAlert</code></td>
	</tr>
	<tr>
		<td>Port Maintenance</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/maintenance_service/PortMaintenanceEventData.json'>JSON</a></td>
		<td><code>equinix.maintenance_service.v2.PortMaintenanceEvent</code></td>
	</tr>
	<tr>
		<td>Route Aggregation</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/route_aggregation/RouteAggregationEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.RouteAggregationEventData</code></td>
	</tr>
	<tr>
		<td>Route Aggregation Rule</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/route_aggregation/RouteAggregationRuleEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.RouteAggregationRuleEventData</code></td>
	</tr>
	<tr>
		<td>Route Filter</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/route_filter/RouteFilterEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.RouteFilterEventData</code></td>
	</tr>
	<tr>
		<td>Route Filter Rule</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/route_filter/RouteFilterRuleEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.RouteFilterRuleEventData</code></td>
	</tr>
	<tr>
		<td>Router</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/router/RouterEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.RouterEventData</code></td>
	</tr>
	<tr>
		<td>Router</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/router/RouterMetricAlert.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.RouterMetricAlert</code></td>
	</tr>
	<tr>
		<td>Router Action</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/router/RouterActionEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.RouterActionEventData</code></td>
	</tr>
	<tr>
		<td>Router Command</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/router/RouterCommandEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.RouterCommandEventData</code></td>
	</tr>
	<tr>
		<td>Routing Protocol Action</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/route_protocol/RoutingProtocolActionEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.RoutingProtocolActionEventData</code></td>
	</tr>
	<tr>
		<td>Service Profile (Deprecated)</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/service_profile/ServiceProfileEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.ServiceProfileEventData</code></td>
	</tr>
	<tr>
		<td>Service Profile Connection</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/service_profile/ServiceProfileConnectionEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.ServiceProfileConnectionEventData</code></td>
	</tr>
	<tr>
		<td>Service Token</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/service_token/ServiceTokenEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.ServiceTokenEventData</code></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/time_service/TimeServiceEventData.json'>JSON</a></td>
		<td><code>equinix.time_service.v2.TimeServiceEventData</code></td>
	</tr>
	<tr>
		<td>Tunnel</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/tunnel/TunnelEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.TunnelEventData</code></td>
	</tr>
	<tr>
		<td>Tunnel Bgpipv4 Session</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/tunnel/TunnelBgpipv4SessionEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.TunnelBgpipv4SessionEventData</code></td>
	</tr>
	<tr>
		<td>Tunnel Bgpipv6 Session</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/fabric/v2/tunnel/TunnelBgpipv6SessionEventData.json'>JSON</a></td>
		<td><code>equinix.fabric.v2.TunnelBgpipv6SessionEventData</code></td>
	</tr>
</table>

</details>

<details>
<summary><b>Events</b> (298)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>Cloud Event Types</th>
		<th>Description</th>
		<th>Release Status</th>
		<th>SLO Category</th>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.metric</td>
		<td>Metrics collected</td>
		<td>released</td>
		<td>-</td>
	</tr>
	<tr>
		<td>App Domain</td>
		<td>equinix.fabric.app_domain.attribute.change_failed</td>
		<td>Application Domain attribute change failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Domain</td>
		<td>equinix.fabric.app_domain.attribute.change_requested</td>
		<td>Application Domain attribute change requested</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Domain</td>
		<td>equinix.fabric.app_domain.attribute.changed</td>
		<td>Application Domain attribute changed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Domain</td>
		<td>equinix.fabric.app_domain.state.deprovisioned</td>
		<td>Application Domain is deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Domain</td>
		<td>equinix.fabric.app_domain.state.deprovisioning_failed</td>
		<td>Application Domain deprovisioning failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Domain</td>
		<td>equinix.fabric.app_domain.state.pending_verification</td>
		<td>Application Domain verification is pending</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Domain</td>
		<td>equinix.fabric.app_domain.state.provisioned</td>
		<td>Application Domain is provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Domain</td>
		<td>equinix.fabric.app_domain.state.provisioning_failed</td>
		<td>Application Domain provisioning failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link</td>
		<td>equinix.fabric.app_link.attribute.change_failed</td>
		<td>Application Link attribute change failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link</td>
		<td>equinix.fabric.app_link.attribute.change_requested</td>
		<td>Application Link attribute change requested</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link</td>
		<td>equinix.fabric.app_link.attribute.changed</td>
		<td>Application Link attribute changed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link</td>
		<td>equinix.fabric.app_link.state.deprovisioned</td>
		<td>Application Link is deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link</td>
		<td>equinix.fabric.app_link.state.deprovisioning</td>
		<td>Application Link is deprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link</td>
		<td>equinix.fabric.app_link.state.deprovisioning_failed</td>
		<td>Application Link deprovisioning failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link</td>
		<td>equinix.fabric.app_link.state.provisioned</td>
		<td>Application Link is provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link</td>
		<td>equinix.fabric.app_link.state.provisioning</td>
		<td>Application Link is provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link</td>
		<td>equinix.fabric.app_link.state.provisioning_failed</td>
		<td>Application Link provisioning failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Domain</td>
		<td>equinix.fabric.app_link_app_domain.state.attached</td>
		<td>Application Domain to Application Link attachment status changed to attached</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Domain</td>
		<td>equinix.fabric.app_link_app_domain.state.attaching</td>
		<td>Application Domain to Application Link attachment status changed to attaching</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Domain</td>
		<td>equinix.fabric.app_link_app_domain.state.attaching_failed</td>
		<td>Application Domain to Application Link attachment status changed to attaching failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Domain</td>
		<td>equinix.fabric.app_link_app_domain.state.detached</td>
		<td>Application Domain to Application Link attachment status changed to detached</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Domain</td>
		<td>equinix.fabric.app_link_app_domain.state.detaching</td>
		<td>Application Domain to Application Link attachment status changed to detaching</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Domain</td>
		<td>equinix.fabric.app_link_app_domain.state.detaching_failed</td>
		<td>Application Domain to Application Link attachment status changed to detaching failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Domain</td>
		<td>equinix.fabric.app_link_app_domain.state.reattaching</td>
		<td>Application Domain to Application Link attachment status changed to reattaching</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Domain</td>
		<td>equinix.fabric.app_link_app_domain.state.reattaching_failed</td>
		<td>Application Domain to Application Link attachment status changed to reattaching failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Processor</td>
		<td>equinix.fabric.app_link_app_processor.state.attached</td>
		<td>Application Processor to Application Link attachment status changed to attached</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Processor</td>
		<td>equinix.fabric.app_link_app_processor.state.attaching</td>
		<td>Application Processor to Application Link attachment status changed to attaching</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Processor</td>
		<td>equinix.fabric.app_link_app_processor.state.attaching_failed</td>
		<td>Application Processor to Application Link attachment status changed to attaching failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Processor</td>
		<td>equinix.fabric.app_link_app_processor.state.detached</td>
		<td>Application Processor to Application Link attachment status changed to detached</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Processor</td>
		<td>equinix.fabric.app_link_app_processor.state.detaching</td>
		<td>Application Processor to Application Link attachment status changed to detaching</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Processor</td>
		<td>equinix.fabric.app_link_app_processor.state.detaching_failed</td>
		<td>Application Processor to Application Link attachment status changed to detaching failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Processor</td>
		<td>equinix.fabric.app_link_app_processor.state.reattaching</td>
		<td>Application Processor to Application Link attachment status changed to reattaching</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Processor</td>
		<td>equinix.fabric.app_link_app_processor.state.reattaching_failed</td>
		<td>Application Processor to Application Link attachment status changed to reattaching failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Service</td>
		<td>equinix.fabric.app_link_app_service.state.attached</td>
		<td>Application Service to Application Link attachment status changed to attached</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Service</td>
		<td>equinix.fabric.app_link_app_service.state.attaching</td>
		<td>Application Service to Application Link attachment status changed to attaching</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Service</td>
		<td>equinix.fabric.app_link_app_service.state.attaching_failed</td>
		<td>Application Service to Application Link attachment status changed to attaching failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Service</td>
		<td>equinix.fabric.app_link_app_service.state.detached</td>
		<td>Application Service to Application Link attachment status changed to detached</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Service</td>
		<td>equinix.fabric.app_link_app_service.state.detaching</td>
		<td>Application Service to Application Link attachment status changed to detaching</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Service</td>
		<td>equinix.fabric.app_link_app_service.state.detaching_failed</td>
		<td>Application Service to Application Link attachment status changed to detaching failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Service</td>
		<td>equinix.fabric.app_link_app_service.state.reattaching</td>
		<td>Application Service to Application Link attachment status changed to reattaching</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Link App Service</td>
		<td>equinix.fabric.app_link_app_service.state.reattaching_failed</td>
		<td>Application Service to Application Link attachment status changed to reattaching failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Processor</td>
		<td>equinix.fabric.app_processor.state.deprovisioned</td>
		<td>Application Processor is deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Processor</td>
		<td>equinix.fabric.app_processor.state.deprovisioning</td>
		<td>Application Processor is deprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Processor</td>
		<td>equinix.fabric.app_processor.state.deprovisioning_failed</td>
		<td>Application Processor deprovisioning failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Processor</td>
		<td>equinix.fabric.app_processor.state.provisioned</td>
		<td>Application Processor is provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Processor</td>
		<td>equinix.fabric.app_processor.state.provisioning</td>
		<td>Application Processor is provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Processor</td>
		<td>equinix.fabric.app_processor.state.provisioning_failed</td>
		<td>Application Processor provisioning failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Service</td>
		<td>equinix.fabric.app_service.attribute.change_failed</td>
		<td>Application Service attribute change failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Service</td>
		<td>equinix.fabric.app_service.attribute.change_requested</td>
		<td>Application Service attribute change requested</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Service</td>
		<td>equinix.fabric.app_service.attribute.changed</td>
		<td>Application Service attribute changed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Service</td>
		<td>equinix.fabric.app_service.state.deprovisioned</td>
		<td>Application Service is deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Service</td>
		<td>equinix.fabric.app_service.state.provisioned</td>
		<td>Application Service is provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Subscription</td>
		<td>equinix.fabric.app_subscription.attribute.change_failed</td>
		<td>Application Subscription attribute change failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Subscription</td>
		<td>equinix.fabric.app_subscription.attribute.change_requested</td>
		<td>Application Subscription attribute change requested</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Subscription</td>
		<td>equinix.fabric.app_subscription.attribute.changed</td>
		<td>Application Subscription attribute changed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Subscription</td>
		<td>equinix.fabric.app_subscription.state.deprovisioned</td>
		<td>Application Subscription is deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Subscription</td>
		<td>equinix.fabric.app_subscription.state.deprovisioning</td>
		<td>Application Subscription is deprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Subscription</td>
		<td>equinix.fabric.app_subscription.state.deprovisioning_failed</td>
		<td>Application Subscription deprovisioning failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Subscription</td>
		<td>equinix.fabric.app_subscription.state.provisioned</td>
		<td>Application Subscription is provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Subscription</td>
		<td>equinix.fabric.app_subscription.state.provisioning</td>
		<td>Application Subscription is provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Subscription</td>
		<td>equinix.fabric.app_subscription.state.provisioning_failed</td>
		<td>Application Subscription provisioning failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Asn</td>
		<td>equinix.fabric.asn.attribute.changed</td>
		<td>ASN changed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Asn</td>
		<td>equinix.fabric.asn.state.deprovisioned</td>
		<td>ASN de-provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Asn</td>
		<td>equinix.fabric.asn.state.deprovisioning</td>
		<td>ASN de-provisioning started</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Asn</td>
		<td>equinix.fabric.asn.state.failed</td>
		<td>ASN provisioning or de-provisioning failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Asn</td>
		<td>equinix.fabric.asn.state.provisioned</td>
		<td>ASN provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Asn</td>
		<td>equinix.fabric.asn.state.provisioning</td>
		<td>ASN provisioning started</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Company Profile</td>
		<td>equinix.fabric.company_profile.attribute.approved</td>
		<td>Company profile update approved</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Company Profile</td>
		<td>equinix.fabric.company_profile.attribute.changing</td>
		<td>Company profile attribute updating</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Company Profile</td>
		<td>equinix.fabric.company_profile.attribute.rejected</td>
		<td>Company profile update rejected</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Company Profile</td>
		<td>equinix.fabric.company_profile.state.approved</td>
		<td>Company profile state changed to approved</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Company Profile</td>
		<td>equinix.fabric.company_profile.state.pending</td>
		<td>Company profile state changed to pending</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Company Profile</td>
		<td>equinix.fabric.company_profile.state.rejected</td>
		<td>Company profile state changed to rejected</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Company Profile</td>
		<td>equinix.fabric.company_profile.tag.approved</td>
		<td>Company profile tag approved</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Company Profile</td>
		<td>equinix.fabric.company_profile.tag.attaching</td>
		<td>Company profile tag attaching</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Company Profile</td>
		<td>equinix.fabric.company_profile.tag.detached</td>
		<td>Company profile tag detached</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Company Profile</td>
		<td>equinix.fabric.company_profile.tag.rejected</td>
		<td>Company profile tag rejected</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.attribute.changed</td>
		<td>Connection named ${connection_name} attributes are changed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.state.deprovisioned</td>
		<td>Connection named ${connection_name} state changed to deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.state.deprovisioning</td>
		<td>Connection named ${connection_name} state changed to deprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.state.failed</td>
		<td>Connection named ${connection_name} state changed to failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.state.pending</td>
		<td>Connection named ${connection_name} state changed to pending</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.state.provisioned</td>
		<td>Connection named ${connection_name} state changed to provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.state.provisioning</td>
		<td>Connection named ${connection_name} state changed to provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.state.reprovisioning</td>
		<td>Connection named ${connection_name} state changed to reprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.status.down</td>
		<td>Connection '${connection_name}' status changed to DOWN</td>
		<td>released</td>
		<td><a href='#purple_event_slo'> <span style='color:purple'>PURPLE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.status.up</td>
		<td>Connection '${connection_name}' status changed to UP</td>
		<td>released</td>
		<td><a href='#purple_event_slo'> <span style='color:purple'>PURPLE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection_configuration.locked</td>
		<td>Connection named ${connection_name} configuration has been locked</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection_configuration.unlocked</td>
		<td>Connection named ${connection_name} configuration has been unlocked</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.metric</td>
		<td>Metrics collected</td>
		<td>released</td>
		<td>-</td>
	</tr>
	<tr>
		<td>Connection Bgpipv4 Session</td>
		<td>equinix.fabric.connection_bgpipv4_session.status.active</td>
		<td>Neighbor ${IP} address session state changed to Active</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv4 Session</td>
		<td>equinix.fabric.connection_bgpipv4_session.status.closing</td>
		<td>Neighbor ${IP} address session state changed to Closing</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv4 Session</td>
		<td>equinix.fabric.connection_bgpipv4_session.status.connect</td>
		<td>Neighbor ${IP} address session state changed to Connect</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv4 Session</td>
		<td>equinix.fabric.connection_bgpipv4_session.status.deleting</td>
		<td>Neighbor ${IP} address session state changed to Deleting</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv4 Session</td>
		<td>equinix.fabric.connection_bgpipv4_session.status.established</td>
		<td>Neighbor ${IP} address session state changed to Established</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv4 Session</td>
		<td>equinix.fabric.connection_bgpipv4_session.status.idle</td>
		<td>Neighbor ${IP} address session state changed to Idle</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv4 Session</td>
		<td>equinix.fabric.connection_bgpipv4_session.status.incomplete</td>
		<td>Neighbor ${IP} address session state changed to Incomplete</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv4 Session</td>
		<td>equinix.fabric.connection_bgpipv4_session.status.open_confirm</td>
		<td>Neighbor ${IP} address session state changed to Open_confirm</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv4 Session</td>
		<td>equinix.fabric.connection_bgpipv4_session.status.open_sent</td>
		<td>Neighbor ${IP} address session state changed to Open_sent</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv4 Session</td>
		<td>equinix.fabric.connection_bgpipv4_session.status.shutdown</td>
		<td>Neighbor ${IP} address session state changed to ShutDown</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv4 Session</td>
		<td>equinix.fabric.connection_bgpipv4_session.status.unknown</td>
		<td>Neighbor ${IP} address session state changed to Unknown</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv6 Session</td>
		<td>equinix.fabric.connection_bgpipv6_session.status.active</td>
		<td>Neighbor ${IP} address session state changed to Active</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv6 Session</td>
		<td>equinix.fabric.connection_bgpipv6_session.status.closing</td>
		<td>Neighbor ${IP} address session state changed to Closing</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv6 Session</td>
		<td>equinix.fabric.connection_bgpipv6_session.status.connect</td>
		<td>Neighbor ${IP} address session state changed to Connect</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv6 Session</td>
		<td>equinix.fabric.connection_bgpipv6_session.status.deleting</td>
		<td>Neighbor ${IP} address session state changed to Deleting</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv6 Session</td>
		<td>equinix.fabric.connection_bgpipv6_session.status.established</td>
		<td>Neighbor ${IP} address session state changed to Established</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv6 Session</td>
		<td>equinix.fabric.connection_bgpipv6_session.status.idle</td>
		<td>Neighbor ${IP} address session state changed to Idle</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv6 Session</td>
		<td>equinix.fabric.connection_bgpipv6_session.status.incomplete</td>
		<td>Neighbor ${IP} address session state changed to Incomplete</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv6 Session</td>
		<td>equinix.fabric.connection_bgpipv6_session.status.open_confirm</td>
		<td>Neighbor ${IP} address session state changed to Open_confirm</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv6 Session</td>
		<td>equinix.fabric.connection_bgpipv6_session.status.open_sent</td>
		<td>Neighbor ${IP} address session state changed to open_sent</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv6 Session</td>
		<td>equinix.fabric.connection_bgpipv6_session.status.shutdown</td>
		<td>Neighbor ${IP} address session state changed to ShutDown</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Bgpipv6 Session</td>
		<td>equinix.fabric.connection_bgpipv6_session.status.unknown</td>
		<td>Neighbor ${IP} address session state changed to Unknown</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Maintenance</td>
		<td>equinix.fabric.connection_maintenance.state.cancelled</td>
		<td>Connection maintenance is cancelled</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Maintenance</td>
		<td>equinix.fabric.connection_maintenance.state.completed</td>
		<td>Connection maintenance is completed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Maintenance</td>
		<td>equinix.fabric.connection_maintenance.state.in_progress</td>
		<td>Connection maintenance is in progress</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Maintenance</td>
		<td>equinix.fabric.connection_maintenance.state.postponed</td>
		<td>Connection maintenance is postponed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Maintenance</td>
		<td>equinix.fabric.connection_maintenance.state.scheduled</td>
		<td>Connection maintenance is scheduled</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Route Aggregation</td>
		<td>equinix.fabric.connection_route_aggregation.state.attached</td>
		<td>Connection Route Aggregation named ${route_aggregation_rule_name} attachment status changed to attached</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Route Aggregation</td>
		<td>equinix.fabric.connection_route_aggregation.state.attaching</td>
		<td>Connection Route Aggregation named ${route_aggregation_rule_name} attachment status changed to attaching</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Route Aggregation</td>
		<td>equinix.fabric.connection_route_aggregation.state.detached</td>
		<td>Connection Route Aggregation named ${route_aggregation_rule_name} attachment status changed to detached</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Route Aggregation</td>
		<td>equinix.fabric.connection_route_aggregation.state.detaching</td>
		<td>Connection Route Aggregation named ${route_aggregation_rule_name} attachment status changed to detaching</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Route Aggregation</td>
		<td>equinix.fabric.connection_route_aggregation.state.failed</td>
		<td>Connection Route Aggregation named ${route_aggregation_rule_name} attachment status changed to failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Route Aggregation</td>
		<td>equinix.fabric.connection_route_aggregation.state.pending_bgp_configuration</td>
		<td>Connection Route Aggregation named ${route_aggregation_rule_name} attachment status changed to pending_bgp_configuration</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Route Filter</td>
		<td>equinix.fabric.connection_route_filter.state.attached</td>
		<td>Connection Route Filter named ${route_filter_rule_name} attachment status changed to attached</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Route Filter</td>
		<td>equinix.fabric.connection_route_filter.state.attaching</td>
		<td>Connection Route Filter named ${route_filter_rule_name} attachment status changed to attaching</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Route Filter</td>
		<td>equinix.fabric.connection_route_filter.state.detached</td>
		<td>Connection Route Filter named ${route_filter_rule_name} attachment status changed to detached</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Route Filter</td>
		<td>equinix.fabric.connection_route_filter.state.detaching</td>
		<td>Connection Route Filter named ${route_filter_rule_name} attachment status changed to detaching</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Route Filter</td>
		<td>equinix.fabric.connection_route_filter.state.failed</td>
		<td>Connection Route Filter named ${route_filter_rule_name} attachment status changed to failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Route Filter</td>
		<td>equinix.fabric.connection_route_filter.state.pending_bgp_configuration</td>
		<td>Connection Route Filter named ${route_filter_rule_name} attachment status changed to pending_bgp_configuration</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Routing Protocol</td>
		<td>equinix.fabric.connection_routing_protocol.state.deprovisioned</td>
		<td>Routing Protocol named ${routing_protocol_name} state changed to deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Routing Protocol</td>
		<td>equinix.fabric.connection_routing_protocol.state.deprovisioning</td>
		<td>Routing Protocol named ${routing_protocol_name} state changed to deprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Routing Protocol</td>
		<td>equinix.fabric.connection_routing_protocol.state.failed</td>
		<td>Routing Protocol named ${routing_protocol_name} state changed to failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Routing Protocol</td>
		<td>equinix.fabric.connection_routing_protocol.state.provisioned</td>
		<td>Routing Protocol named ${routing_protocol_name} state changed to provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Routing Protocol</td>
		<td>equinix.fabric.connection_routing_protocol.state.provisioning</td>
		<td>Routing Protocol named ${routing_protocol_name} state changed to provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection Routing Protocol</td>
		<td>equinix.fabric.connection_routing_protocol.state.reprovisioning</td>
		<td>Routing Protocol named ${routing_protocol_name} state changed to reprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Interconnect</td>
		<td>equinix.fabric.interconnect.attribute.changed</td>
		<td>Fabric One named ${interconnect_name} attributes are changed</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Interconnect</td>
		<td>equinix.fabric.interconnect.state.deprovisioned</td>
		<td>Fabric One named ${interconnect_name} state changed to deprovisioned</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Interconnect</td>
		<td>equinix.fabric.interconnect.state.deprovisioning</td>
		<td>Fabric One named ${interconnect_name} state changed to deprovisioning</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Interconnect</td>
		<td>equinix.fabric.interconnect.state.failed</td>
		<td>Fabric One named ${interconnect_name} state changed to failed</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Interconnect</td>
		<td>equinix.fabric.interconnect.state.provisioned</td>
		<td>Fabric One named ${interconnect_name} state changed to provisioned</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Interconnect</td>
		<td>equinix.fabric.interconnect.state.provisioning</td>
		<td>Fabric One named ${interconnect_name} state changed to provisioning</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Access</td>
		<td>equinix.fabric.internet_access.attribute.changed</td>
		<td>Internet access service changed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Access</td>
		<td>equinix.fabric.internet_access.attribute.changing</td>
		<td>Internet access service changing</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Access</td>
		<td>equinix.fabric.internet_access.attribute.failed</td>
		<td>Internet access service changed failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Access</td>
		<td>equinix.fabric.internet_access.state.deprovisioned</td>
		<td>Internet access service de-provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Access</td>
		<td>equinix.fabric.internet_access.state.deprovisioning</td>
		<td>Internet access service de-provisioning started</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Access</td>
		<td>equinix.fabric.internet_access.state.failed</td>
		<td>Internet access service provisioning or de-provisioning failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Access</td>
		<td>equinix.fabric.internet_access.state.provisioned</td>
		<td>Internet access service provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Access</td>
		<td>equinix.fabric.internet_access.state.provisioning</td>
		<td>Internet access service provisioning started</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Exchange</td>
		<td>equinix.fabric.internet_exchange.state.activating</td>
		<td>IX - Exchange Service is activating</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Exchange</td>
		<td>equinix.fabric.internet_exchange.state.activating_failed</td>
		<td>IX - Exchange Service activation failed</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Exchange</td>
		<td>equinix.fabric.internet_exchange.state.deprovisioned</td>
		<td>IX - Exchange Service is deprovisioned</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Exchange</td>
		<td>equinix.fabric.internet_exchange.state.deprovisioning</td>
		<td>IX - Exchange Service is deprovisioning</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Exchange</td>
		<td>equinix.fabric.internet_exchange.state.deprovisioning_failed</td>
		<td>IX - Exchange Service deprovisioning failed</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Exchange</td>
		<td>equinix.fabric.internet_exchange.state.pending_activation</td>
		<td>IX - Exchange Service is pending activation</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Exchange</td>
		<td>equinix.fabric.internet_exchange.state.provisioned</td>
		<td>IX - Exchange Service is provisioned</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Exchange</td>
		<td>equinix.fabric.internet_exchange.state.provisioning</td>
		<td>IX - Exchange Service is provisioning</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Exchange</td>
		<td>equinix.fabric.internet_exchange.state.provisioning_failed</td>
		<td>IX - Exchange Service provisioning failed</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Exchange</td>
		<td>equinix.fabric.internet_exchange.state.reprovisioning</td>
		<td>IX - Exchange Service is reprovisioning</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Internet Exchange</td>
		<td>equinix.fabric.internet_exchange.state.reprovisioning_failed</td>
		<td>IX - Exchange Service reprovisioning failed</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Ip Block</td>
		<td>equinix.fabric.ip_block.state.deprovisioned</td>
		<td>Ip Block deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Ip Block</td>
		<td>equinix.fabric.ip_block.state.deprovisioning</td>
		<td>Ip Block deprovisioning started</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Ip Block</td>
		<td>equinix.fabric.ip_block.state.failed</td>
		<td>Ip Block provisioning or deprovisioning failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Ip Block</td>
		<td>equinix.fabric.ip_block.state.provisioned</td>
		<td>Ip Block provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Ip Block</td>
		<td>equinix.fabric.ip_block.state.provisioning</td>
		<td>Ip Block provisioning started</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metric</td>
		<td>Metrics collected</td>
		<td>released</td>
		<td>-</td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metric</td>
		<td>Metrics collected</td>
		<td>released</td>
		<td>-</td>
	</tr>
	<tr>
		<td>Network</td>
		<td>equinix.fabric.network.attribute.changed</td>
		<td>network named ${network_name} attribute changed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Network</td>
		<td>equinix.fabric.network.state.deprovisioned</td>
		<td>Network named ${network_name} state changed to deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Network</td>
		<td>equinix.fabric.network.state.deprovisioning</td>
		<td>Network named ${network_name} state changed to deprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Network</td>
		<td>equinix.fabric.network.state.provisioned</td>
		<td>Network named ${network_name} state changed to provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Network</td>
		<td>equinix.fabric.network.state.provisioning</td>
		<td>Network named ${network_name} state changed to provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Optical Connect</td>
		<td>equinix.fabric.optical_connect.state.deprovisioned</td>
		<td>Optical Connect is deprovisioned</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Optical Connect</td>
		<td>equinix.fabric.optical_connect.state.deprovisioning</td>
		<td>Optical Connect is deprovisioning</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Optical Connect</td>
		<td>equinix.fabric.optical_connect.state.failed</td>
		<td>Optical Connect is provisioning failed</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Optical Connect</td>
		<td>equinix.fabric.optical_connect.state.provisioned</td>
		<td>Optical Connect is provisioned</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Optical Connect</td>
		<td>equinix.fabric.optical_connect.state.provisioning</td>
		<td>Optical Connect is provisioning</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Optical Connect</td>
		<td>equinix.fabric.optical_connect.state.reprovisioning</td>
		<td>Optical Connect is reprovisioning</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Phyiscal Port</td>
		<td>equinix.fabric.metric</td>
		<td>Metrics collected</td>
		<td>released</td>
		<td>-</td>
	</tr>
	<tr>
		<td>Physical Port</td>
		<td>equinix.fabric.physical_port.state.deprovisioned</td>
		<td>Physical port ${port_id} state changed to deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Physical Port</td>
		<td>equinix.fabric.physical_port.state.deprovisioning</td>
		<td>Physical port ${port_id} state changed to deprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Physical Port</td>
		<td>equinix.fabric.physical_port.state.failed</td>
		<td>Physical port ${port_id} state changed to failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Physical Port</td>
		<td>equinix.fabric.physical_port.state.pending_cross_connect</td>
		<td>Physical port ${port_id} state changed to pending_cross_connect</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Physical Port</td>
		<td>equinix.fabric.physical_port.state.provisioned</td>
		<td>Physical port ${port_id} state changed to provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Physical Port</td>
		<td>equinix.fabric.physical_port.state.provisioning</td>
		<td>Physical port ${port_id} state changed to provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Physical Port</td>
		<td>equinix.fabric.physical_port.status.down</td>
		<td>Physical port '${port_name}' status changed to DOWN</td>
		<td>released</td>
		<td><a href='#purple_event_slo'> <span style='color:purple'>PURPLE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Physical Port</td>
		<td>equinix.fabric.physical_port.status.up</td>
		<td>Physical port '${port_name}' status changed to UP</td>
		<td>released</td>
		<td><a href='#purple_event_slo'> <span style='color:purple'>PURPLE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.metric</td>
		<td>Metrics collected</td>
		<td>released</td>
		<td>-</td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.state.deprovisioned</td>
		<td>Virtual port named ${port_name} state changed to deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.state.deprovisioning</td>
		<td>Virtual port named ${port_name} state changed to deprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.state.failed</td>
		<td>Virtual port named ${port_name} state changed to failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.state.inactive</td>
		<td>Virtual port named ${port_name} state changed to inactive</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.state.provisioned</td>
		<td>Virtual port named ${port_name} state changed to provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.state.provisioning</td>
		<td>Virtual port named ${port_name} state changed to provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.state.reprovisioning</td>
		<td>Virtual port named ${port_name} state changed to reprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.status.down</td>
		<td>Virtual port '${port_name}' status changed to DOWN</td>
		<td>released</td>
		<td><a href='#purple_event_slo'> <span style='color:purple'>PURPLE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.status.inactive</td>
		<td>Virtual port '${port_name}' status changed to INACTIVE</td>
		<td>released</td>
		<td><a href='#purple_event_slo'> <span style='color:purple'>PURPLE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.status.up</td>
		<td>Virtual port '${port_name}' status changed to UP</td>
		<td>released</td>
		<td><a href='#purple_event_slo'> <span style='color:purple'>PURPLE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port_configuration.locked</td>
		<td>Port named ${port_name} configuration has been locked</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port_configuration.unlocked</td>
		<td>Port named ${port_name} configuration has been unlocked</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port Maintenance</td>
		<td>equinix.fabric.port_maintenance.state.cancelled</td>
		<td>Port maintenance is cancelled</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port Maintenance</td>
		<td>equinix.fabric.port_maintenance.state.completed</td>
		<td>Port maintenance is completed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port Maintenance</td>
		<td>equinix.fabric.port_maintenance.state.in_progress</td>
		<td>Port maintenance is in progress</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port Maintenance</td>
		<td>equinix.fabric.port_maintenance.state.postponed</td>
		<td>Port maintenance is postponed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port Maintenance</td>
		<td>equinix.fabric.port_maintenance.state.scheduled</td>
		<td>Port maintenance is scheduled</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation</td>
		<td>equinix.fabric.route_aggregation.attribute.changed</td>
		<td>Route Aggregation named ${route_aggregation_name} attribute changed</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation</td>
		<td>equinix.fabric.route_aggregation.state.deprovisioned</td>
		<td>Route Aggregation named ${route_aggregation_name} state changed to deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation</td>
		<td>equinix.fabric.route_aggregation.state.deprovisioning</td>
		<td>Route Aggregation named ${route_aggregation_name} state changed to deprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation</td>
		<td>equinix.fabric.route_aggregation.state.not_deprovisioned</td>
		<td>Route Aggregation named ${route_aggregation_name} state changed to not_deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation</td>
		<td>equinix.fabric.route_aggregation.state.not_provisioned</td>
		<td>Route Aggregation named ${route_aggregation_name} state changed to not_provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation</td>
		<td>equinix.fabric.route_aggregation.state.provisioned</td>
		<td>Route Aggregation named ${route_aggregation_name} state changed to provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation</td>
		<td>equinix.fabric.route_aggregation.state.provisioning</td>
		<td>Route Aggregation named ${route_aggregation_name} state changed to provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation</td>
		<td>equinix.fabric.route_aggregation.state.reprovisioning</td>
		<td>Route Aggregation named ${route_aggregation_name} state changed to reprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation Rule</td>
		<td>equinix.fabric.route_aggregation_rule.attribute.changed</td>
		<td>Route Aggregation Rule named ${route_aggregation_rule_name} attribute changed</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation Rule</td>
		<td>equinix.fabric.route_aggregation_rule.state.deprovisioned</td>
		<td>Route Aggregation Rule named ${route_aggregation_rule_name} state changed to deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation Rule</td>
		<td>equinix.fabric.route_aggregation_rule.state.deprovisioning</td>
		<td>Route Aggregation Rule named ${route_aggregation_rule_name} state changed to deprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation Rule</td>
		<td>equinix.fabric.route_aggregation_rule.state.failed</td>
		<td>Route Aggregation Rule named ${route_aggregation_rule_name} state changed to failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation Rule</td>
		<td>equinix.fabric.route_aggregation_rule.state.provisioned</td>
		<td>Route Aggregation Rule named ${route_aggregation_rule_name} state changed to provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation Rule</td>
		<td>equinix.fabric.route_aggregation_rule.state.provisioning</td>
		<td>Route Aggregation Rule named ${route_aggregation_rule_name} state changed to provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Aggregation Rule</td>
		<td>equinix.fabric.route_aggregation_rule.state.reprovisioning</td>
		<td>Route Aggregation Rule named ${route_aggregation_rule_name} state changed to reprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter</td>
		<td>equinix.fabric.route_filter.attribute.changed</td>
		<td>Route Filter named ${route_filter_name} attribute changed</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter</td>
		<td>equinix.fabric.route_filter.state.deprovisioned</td>
		<td>Route Filter named ${route_filter_name} state changed to deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter</td>
		<td>equinix.fabric.route_filter.state.deprovisioning</td>
		<td>Route Filter named ${route_filter_name} state changed to deprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter</td>
		<td>equinix.fabric.route_filter.state.not_deprovisioned</td>
		<td>Route Filter named ${route_filter_name} state changed to not_deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter</td>
		<td>equinix.fabric.route_filter.state.not_provisioned</td>
		<td>Route Filter named ${route_filter_name} state changed to not_provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter</td>
		<td>equinix.fabric.route_filter.state.provisioned</td>
		<td>Route Filter named ${route_filter_name} state changed to provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter</td>
		<td>equinix.fabric.route_filter.state.provisioning</td>
		<td>Route Filter named ${route_filter_name} state changed to provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter</td>
		<td>equinix.fabric.route_filter.state.reprovisioning</td>
		<td>Route Filter named ${route_filter_name} state changed to reprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter Rule</td>
		<td>equinix.fabric.route_filter_rule.attribute.changed</td>
		<td>Route Filter Rule named ${route_filter_rule_name} attribute changed</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter Rule</td>
		<td>equinix.fabric.route_filter_rule.state.deprovisioned</td>
		<td>Route Filter Rule named ${route_filter_rule_name} state changed to deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter Rule</td>
		<td>equinix.fabric.route_filter_rule.state.deprovisioning</td>
		<td>Route Filter Rule named ${route_filter_rule_name} state changed to deprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter Rule</td>
		<td>equinix.fabric.route_filter_rule.state.failed</td>
		<td>Route Filter Rule named ${route_filter_rule_name} state changed to failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter Rule</td>
		<td>equinix.fabric.route_filter_rule.state.provisioned</td>
		<td>Route Filter Rule named ${route_filter_rule_name} state changed to provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter Rule</td>
		<td>equinix.fabric.route_filter_rule.state.provisioning</td>
		<td>Route Filter Rule named ${route_filter_rule_name} state changed to provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Route Filter Rule</td>
		<td>equinix.fabric.route_filter_rule.state.reprovisioning</td>
		<td>Route Filter Rule named ${route_filter_rule_name} state changed to reprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router</td>
		<td>equinix.fabric.router.attribute.changed</td>
		<td>Router named ${router_name} attribute changed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router</td>
		<td>equinix.fabric.router.state.deprovisioned</td>
		<td>Router named ${router_name} successfully deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router</td>
		<td>equinix.fabric.router.state.deprovisioning</td>
		<td>Router named ${router_name} state changed to deprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router</td>
		<td>equinix.fabric.router.state.failed</td>
		<td>Router named ${router_name} state changed to failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router</td>
		<td>equinix.fabric.router.state.not_deprovisioned</td>
		<td>Router named ${router_name} state changed to not_deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router</td>
		<td>equinix.fabric.router.state.not_provisioned</td>
		<td>Router named ${router_name} state changed to not_provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router</td>
		<td>equinix.fabric.router.state.provisioned</td>
		<td>Router named ${router_name} successfully provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router</td>
		<td>equinix.fabric.router.state.provisioning</td>
		<td>Router named ${router_name} state changed to provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router</td>
		<td>equinix.fabric.router.state.reprovisioning</td>
		<td>Router named ${router_name} state changed to reprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router Action</td>
		<td>equinix.fabric.router_action.state.failed</td>
		<td>Router Action state changed to failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router Action</td>
		<td>equinix.fabric.router_action.state.pending</td>
		<td>Router Action state changed to pending</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router Action</td>
		<td>equinix.fabric.router_action.state.succeeded</td>
		<td>Router Action state changed to succeeded</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router Command</td>
		<td>equinix.fabric.router_command.state.deleted</td>
		<td>Router Command state changed to deleted</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router Command</td>
		<td>equinix.fabric.router_command.state.failed</td>
		<td>Router Command state changed to failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router Command</td>
		<td>equinix.fabric.router_command.state.pending</td>
		<td>Router Command state changed to pending</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router Command</td>
		<td>equinix.fabric.router_command.state.succeeded</td>
		<td>Router Command state changed to succeeded</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Routing Protocol Action</td>
		<td>equinix.fabric.routing_protocol_action.state.failed</td>
		<td>Routing Protocol Action state changed to failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Routing Protocol Action</td>
		<td>equinix.fabric.routing_protocol_action.state.pending</td>
		<td>Routing Protocol Action state changed to pending</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Routing Protocol Action</td>
		<td>equinix.fabric.routing_protocol_action.state.succeeded</td>
		<td>Routing Protocol Action state changed to succeeded</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Profile (Deprecated)</td>
		<td>equinix.fabric.service_profile.connection.deprovisioned</td>
		<td>Service Profile Connection ${connection_name} state changed to deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Profile (Deprecated)</td>
		<td>equinix.fabric.service_profile.connection.failed</td>
		<td>Service Profile Connection ${connection_name} state changed to failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Profile (Deprecated)</td>
		<td>equinix.fabric.service_profile.connection.pending</td>
		<td>Service Profile Connection ${connection_name} state changed to pending</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Profile (Deprecated)</td>
		<td>equinix.fabric.service_profile.connection.provisioned</td>
		<td>Service Profile Connection ${connection_name} state changed to provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Profile Connection</td>
		<td>equinix.fabric.service_profile_connection.state.deprovisioned</td>
		<td>Service Profile Connection ${connection_name} state changed to deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Profile Connection</td>
		<td>equinix.fabric.service_profile_connection.state.failed</td>
		<td>Service Profile Connection ${connection_name} state changed to failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Profile Connection</td>
		<td>equinix.fabric.service_profile_connection.state.pending</td>
		<td>Service Profile Connection ${connection_name} state changed to pending</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Profile Connection</td>
		<td>equinix.fabric.service_profile_connection.state.provisioned</td>
		<td>Service Profile Connection ${connection_name} state changed to provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Token</td>
		<td>equinix.fabric.service_token.attribute.changed</td>
		<td>Token successfully updated</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Token</td>
		<td>equinix.fabric.service_token.resend_email_notification.failed</td>
		<td>Token resend email notification failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Token</td>
		<td>equinix.fabric.service_token.resend_email_notification.succeeded</td>
		<td>Token resend email notification succeeded</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Token</td>
		<td>equinix.fabric.service_token.state.active</td>
		<td>Token successfully activated</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Token</td>
		<td>equinix.fabric.service_token.state.deleted</td>
		<td>Token successfully deleted</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Token</td>
		<td>equinix.fabric.service_token.state.expired</td>
		<td>Token expired</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Service Token</td>
		<td>equinix.fabric.service_token.state.inactive</td>
		<td>Token successfully deactivated</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td>equinix.fabric.time_service.state.cancelled</td>
		<td>Time Service is cancelled</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td>equinix.fabric.time_service.state.configured</td>
		<td>Time Service is configured</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td>equinix.fabric.time_service.state.configuring</td>
		<td>Time Service is configuring</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td>equinix.fabric.time_service.state.configuring_failed</td>
		<td>Time Service is configuring failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td>equinix.fabric.time_service.state.deprovisioned</td>
		<td>Time Service is deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td>equinix.fabric.time_service.state.deprovisioning</td>
		<td>Time Service is deprovisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td>equinix.fabric.time_service.state.deprovisioning_failed</td>
		<td>Time Service is deprovisioning failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td>equinix.fabric.time_service.state.draft</td>
		<td>Time Service is in draft state</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td>equinix.fabric.time_service.state.provisioned</td>
		<td>Time Service is provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td>equinix.fabric.time_service.state.provisioning</td>
		<td>Time Service is provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td>equinix.fabric.time_service.state.provisioning_failed</td>
		<td>Time Service is provisioning failed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td>equinix.fabric.time_service.status.degraded</td>
		<td>Time Service status changed to degraded</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td>equinix.fabric.time_service.status.down</td>
		<td>Time Service status changed to down</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Time Service</td>
		<td>equinix.fabric.time_service.status.up</td>
		<td>Time Service status changed to up</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Tunnel</td>
		<td>equinix.fabric.tunnel.status.down</td>
		<td>Tunnel Interface ${tunnel_interface_name}: Operationally Down - Remote Peer Unreachable</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Tunnel</td>
		<td>equinix.fabric.tunnel.status.up</td>
		<td>Tunnel Interface ${tunnel_interface_name}: Operationally Up</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Tunnel Bgpipv4 Session</td>
		<td>equinix.fabric.tunnel_bgpipv4_session.status.active</td>
		<td>BGP peer ${ipv4_address} (AS ${asn}) session active</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Tunnel Bgpipv4 Session</td>
		<td>equinix.fabric.tunnel_bgpipv4_session.status.connect</td>
		<td>BGP peer ${ipv4_address} (AS ${asn}) session connect</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Tunnel Bgpipv4 Session</td>
		<td>equinix.fabric.tunnel_bgpipv4_session.status.established</td>
		<td>BGP peer ${ipv4_address} (AS ${asn}) session established</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Tunnel Bgpipv4 Session</td>
		<td>equinix.fabric.tunnel_bgpipv4_session.status.idle</td>
		<td>BGP peer ${ipv4_address} (AS ${asn}) session idle</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Tunnel Bgpipv4 Session</td>
		<td>equinix.fabric.tunnel_bgpipv4_session.status.open_confirm</td>
		<td>BGP peer ${ipv4_address} (AS ${asn}) session open_confirm</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Tunnel Bgpipv4 Session</td>
		<td>equinix.fabric.tunnel_bgpipv4_session.status.open_sent</td>
		<td>BGP peer ${ipv4_address} (AS ${asn}) session open_sent</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Tunnel Bgpipv6 Session</td>
		<td>equinix.fabric.tunnel_bgpipv6_session.status.active</td>
		<td>BGP peer ${ipv6_address} (AS ${asn}) session active</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Tunnel Bgpipv6 Session</td>
		<td>equinix.fabric.tunnel_bgpipv6_session.status.connect</td>
		<td>BGP peer ${ipv6_address} (AS ${asn}) session connect</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Tunnel Bgpipv6 Session</td>
		<td>equinix.fabric.tunnel_bgpipv6_session.status.established</td>
		<td>BGP peer ${ipv6_address} (AS ${asn}) session established</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Tunnel Bgpipv6 Session</td>
		<td>equinix.fabric.tunnel_bgpipv6_session.status.idle</td>
		<td>BGP peer ${ipv6_address} (AS ${asn}) session idle</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Tunnel Bgpipv6 Session</td>
		<td>equinix.fabric.tunnel_bgpipv6_session.status.open_confirm</td>
		<td>BGP peer ${ipv6_address} (AS ${asn}) session open_confirm</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Tunnel Bgpipv6 Session</td>
		<td>equinix.fabric.tunnel_bgpipv6_session.status.open_sent</td>
		<td>BGP peer ${ipv6_address} (AS ${asn}) session open_sent</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
</table>

</details>

<details>
<summary><b>Alerts</b> (403)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>Cloud Event Types</th>
		<th>Description</th>
		<th>Release Status</th>
		<th>SLO Category</th>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_bytes_rx.count</td>
		<td>Application Link egress received bytes count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_bytes_tx.count</td>
		<td>Application Link egress transmitted bytes count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_connections_erred.count</td>
		<td>Application Link egress erred connections count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_connections_retried.count</td>
		<td>Application Link egress retried connections count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_down.count</td>
		<td>Application Link egress backend down count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_down.time</td>
		<td>Application Link egress backend downtime is ${operator} ${operand} seconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_requests_queued.count</td>
		<td>Application Link egress queued requests count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_requests_queued.time</td>
		<td>Application Link egress average queued request time is ${operator} ${operand} seconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_requests_redispatched.count</td>
		<td>Application Link egress redispatched requests count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_responses.latency</td>
		<td>Application Link egress average response latency is ${operator} ${operand} seconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_responses_erred.count</td>
		<td>Application Link egress erred responses count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.ingress_bytes_rx.count</td>
		<td>Application Link ingress received bytes count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.ingress_bytes_tx.count</td>
		<td>Application Link ingress transmitted bytes count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.ingress_requests_erred.count</td>
		<td>Application Link ingress erred requests count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.ingress_sessions.rate</td>
		<td>Application Link ingress sessions rate is ${operator} ${operand} sessions/sec</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.bandwidth_rx.usage</td>
		<td>Connection inbound bandwidth usage is ${operator} ${operand} bit/s</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.bandwidth_rx.utilization</td>
		<td>Connection inbound bandwidth utilization is ${operator} ${operand}%</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.bandwidth_tx.usage</td>
		<td>Connection outbound bandwidth usage is ${operator} ${operand} bit/s</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.bandwidth_tx.utilization</td>
		<td>Connection outbound bandwidth utilization is ${operator} ${operand}%</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.installed_routes_ipv4.utilization</td>
		<td>Utilization of connection active IPv4 routes is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.installed_routes_ipv6.utilization</td>
		<td>Utilization of connection active IPv6 routes is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.packets_dropped_rx_aside_rateexceeded.count</td>
		<td>Connection A side inbound dropped packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.packets_dropped_rx_zside_rateexceeded.count</td>
		<td>Connection Z side inbound dropped packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.packets_dropped_tx_aside_rateexceeded.count</td>
		<td>Connection A side outbound dropped packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.packets_dropped_tx_zside_rateexceeded.count</td>
		<td>Connection Z side outbound dropped packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.egress_bytes_rx.count</td>
		<td>Application Link egress received bytes count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.egress_bytes_tx.count</td>
		<td>Application Link egress transmitted bytes count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.egress_connections_erred.count</td>
		<td>Application Link egress erred connections count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.egress_connections_retried.count</td>
		<td>Application Link egress retried connections count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.egress_down.count</td>
		<td>Application Link egress backend down count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.egress_down.time</td>
		<td>Application Link egress backend downtime is ${operator} ${operand} seconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.egress_requests_queued.count</td>
		<td>Application Link egress queued requests count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.egress_requests_queued.time</td>
		<td>Application Link egress average queued request time is ${operator} ${operand} seconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.egress_requests_redispatched.count</td>
		<td>Application Link egress redispatched requests count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.egress_responses.latency</td>
		<td>Application Link egress average response latency is ${operator} ${operand} seconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.egress_responses_erred.count</td>
		<td>Application Link egress erred responses count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.ingress_bytes_rx.count</td>
		<td>Application Link ingress received bytes count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.ingress_bytes_tx.count</td>
		<td>Application Link ingress transmitted bytes count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.ingress_requests_erred.count</td>
		<td>Application Link ingress erred requests count is ${operator} ${operand}</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.app_link.ingress_sessions.rate</td>
		<td>Application Link ingress sessions rate is ${operator} ${operand} sessions/sec</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.connection.bandwidth_rx.usage</td>
		<td>Connection inbound bandwidth usage is ${operator} ${operand} bit/s</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.connection.bandwidth_rx.utilization</td>
		<td>Connection inbound bandwidth utilization is ${operator} ${operand}%</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.connection.bandwidth_tx.usage</td>
		<td>Connection outbound bandwidth usage is ${operator} ${operand} bit/s</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.connection.bandwidth_tx.utilization</td>
		<td>Connection outbound bandwidth utilization is ${operator} ${operand}%</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.connection.installed_routes_ipv4.utilization</td>
		<td>Utilization of connection active IPv4 routes is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.connection.installed_routes_ipv6.utilization</td>
		<td>Utilization of connection active IPv6 routes is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.connection.packets_dropped_rx_aside_rateexceeded.count</td>
		<td>Connection A side inbound dropped packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.connection.packets_dropped_rx_zside_rateexceeded.count</td>
		<td>Connection Z side inbound dropped packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.connection.packets_dropped_tx_aside_rateexceeded.count</td>
		<td>Connection A side outbound dropped packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.connection.packets_dropped_tx_zside_rateexceeded.count</td>
		<td>Connection Z side outbound dropped packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.am_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Amsterdam to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.am_{metroCode}.latency</td>
		<td>Metro latency from Amsterdam to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.at_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Atlanta to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.at_{metroCode}.latency</td>
		<td>Metro latency from Atlanta to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ba_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Barcelona to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ba_{metroCode}.latency</td>
		<td>Metro latency from Barcelona to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.bg_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Bogota to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.bg_{metroCode}.latency</td>
		<td>Metro latency from Bogota to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.bl_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Brussels to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.bl_{metroCode}.latency</td>
		<td>Metro latency from Brussels to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.bo_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Boston to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.bo_{metroCode}.latency</td>
		<td>Metro latency from Boston to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.bx_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Bordeaux to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.bx_{metroCode}.latency</td>
		<td>Metro latency from Bordeaux to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ca_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Canberra to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ca_{metroCode}.latency</td>
		<td>Metro latency from Canberra to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ch_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Chicago to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ch_{metroCode}.latency</td>
		<td>Metro latency from Chicago to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.cl_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Calgary to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.cl_{metroCode}.latency</td>
		<td>Metro latency from Calgary to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.cn_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Chennai to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.cn_{metroCode}.latency</td>
		<td>Metro latency from Chennai to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.cu_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Culpeper to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.cu_{metroCode}.latency</td>
		<td>Metro latency from Culpeper to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.da_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Dallas to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.da_{metroCode}.latency</td>
		<td>Metro latency from Dallas to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.db_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Dublin to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.db_{metroCode}.latency</td>
		<td>Metro latency from Dublin to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.dc_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Ashburn to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.dc_{metroCode}.latency</td>
		<td>Metro latency from Ashburn to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.de_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Denver to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.de_{metroCode}.latency</td>
		<td>Metro latency from Denver to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.dx_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Dubai to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.dx_{metroCode}.latency</td>
		<td>Metro latency from Dubai to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.fr_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Frankfurt to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.fr_{metroCode}.latency</td>
		<td>Metro latency from Frankfurt to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.gv_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Geneva to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.gv_{metroCode}.latency</td>
		<td>Metro latency from Geneva to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.he_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Helsinki to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.he_{metroCode}.latency</td>
		<td>Metro latency from Helsinki to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.hh_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Hamburg to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.hh_{metroCode}.latency</td>
		<td>Metro latency from Hamburg to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.hk_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Hong Kong to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.hk_{metroCode}.latency</td>
		<td>Metro latency from Hong Kong to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ho_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Houston to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ho_{metroCode}.latency</td>
		<td>Metro latency from Houston to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.il_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Istanbul to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.il_{metroCode}.latency</td>
		<td>Metro latency from Istanbul to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.jh_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Johor to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.jh_{metroCode}.latency</td>
		<td>Metro latency from Johor to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.jk_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Jakarta to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.jk_{metroCode}.latency</td>
		<td>Metro latency from Jakarta to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.jn_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Johannesburg to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.jn_{metroCode}.latency</td>
		<td>Metro latency from Johannesburg to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ka_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Kamloops to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ka_{metroCode}.latency</td>
		<td>Metro latency from Kamloops to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.kl_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Kuala Lumpur to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.kl_{metroCode}.latency</td>
		<td>Metro latency from Kuala Lumpur to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.la_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Los Angeles to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.la_{metroCode}.latency</td>
		<td>Metro latency from Los Angeles to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ld_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from London to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ld_{metroCode}.latency</td>
		<td>Metro latency from London to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.lm_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Lima to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.lm_{metroCode}.latency</td>
		<td>Metro latency from Lima to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ls_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Lisbon to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ls_{metroCode}.latency</td>
		<td>Metro latency from Lisbon to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ma_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Manchester to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ma_{metroCode}.latency</td>
		<td>Metro latency from Manchester to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.mb_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Mumbai to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.mb_{metroCode}.latency</td>
		<td>Metro latency from Mumbai to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.md_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Madrid to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.md_{metroCode}.latency</td>
		<td>Metro latency from Madrid to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.me_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Melbourne to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.me_{metroCode}.latency</td>
		<td>Metro latency from Melbourne to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.mi_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Miami to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.mi_{metroCode}.latency</td>
		<td>Metro latency from Miami to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ml_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Milan to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ml_{metroCode}.latency</td>
		<td>Metro latency from Milan to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.mn_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Manila to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.mn_{metroCode}.latency</td>
		<td>Metro latency from Manila to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.mo_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Monterrey to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.mo_{metroCode}.latency</td>
		<td>Metro latency from Monterrey to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.mt_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Montreal to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.mt_{metroCode}.latency</td>
		<td>Metro latency from Montreal to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.mu_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Munich to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.mu_{metroCode}.latency</td>
		<td>Metro latency from Munich to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.mx_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Mexico City to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.mx_{metroCode}.latency</td>
		<td>Metro latency from Mexico City to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ny_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from New York to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ny_{metroCode}.latency</td>
		<td>Metro latency from New York to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.os_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Osaka to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.os_{metroCode}.latency</td>
		<td>Metro latency from Osaka to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ot_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Ottawa to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ot_{metroCode}.latency</td>
		<td>Metro latency from Ottawa to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.pa_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Paris to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.pa_{metroCode}.latency</td>
		<td>Metro latency from Paris to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.pe_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Perth to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.pe_{metroCode}.latency</td>
		<td>Metro latency from Perth to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ph_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Philadelphia to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ph_{metroCode}.latency</td>
		<td>Metro latency from Philadelphia to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.rj_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Rio de Janeiro to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.rj_{metroCode}.latency</td>
		<td>Metro latency from Rio de Janeiro to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.se_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Seattle to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.se_{metroCode}.latency</td>
		<td>Metro latency from Seattle to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.sg_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Singapore to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.sg_{metroCode}.latency</td>
		<td>Metro latency from Singapore to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.sk_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Stockholm to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.sk_{metroCode}.latency</td>
		<td>Metro latency from Stockholm to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.sl_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Seoul to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.sl_{metroCode}.latency</td>
		<td>Metro latency from Seoul to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.so_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Sofia to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.so_{metroCode}.latency</td>
		<td>Metro latency from Sofia to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.sp_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Sao Paulo to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.sp_{metroCode}.latency</td>
		<td>Metro latency from Sao Paulo to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.st_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Santiago to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.st_{metroCode}.latency</td>
		<td>Metro latency from Santiago to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.sv_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Silicon Valley to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.sv_{metroCode}.latency</td>
		<td>Metro latency from Silicon Valley to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.sy_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Sydney to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.sy_{metroCode}.latency</td>
		<td>Metro latency from Sydney to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.tr_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Toronto to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.tr_{metroCode}.latency</td>
		<td>Metro latency from Toronto to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ty_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Tokyo to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.ty_{metroCode}.latency</td>
		<td>Metro latency from Tokyo to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.va_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Vancouver to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.va_{metroCode}.latency</td>
		<td>Metro latency from Vancouver to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.wa_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Warsaw to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.wa_{metroCode}.latency</td>
		<td>Metro latency from Warsaw to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.wi_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Winnipeg to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.wi_{metroCode}.latency</td>
		<td>Metro latency from Winnipeg to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.zh_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Zurich to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.metro.zh_{metroCode}.latency</td>
		<td>Metro latency from Zurich to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.port.bandwidth_rx.usage</td>
		<td>Port inbound bandwidth usage is ${operator} ${operand} bit/s</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.port.bandwidth_rx.utilization</td>
		<td>Port inbound bandwidth utilization is ${operator} ${operand}%</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.port.bandwidth_tx.usage</td>
		<td>Port outbound bandwidth usage is ${operator} ${operand} bit/s</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.port.bandwidth_tx.utilization</td>
		<td>Port outbound bandwidth utilization is ${operator} ${operand}%</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.port.packets_dropped_rx.count</td>
		<td>Port inbound dropped packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.port.packets_dropped_tx.count</td>
		<td>Port outbound dropped packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.port.packets_erred_rx.count</td>
		<td>Port inbound erred packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.port.packets_erred_tx.count</td>
		<td>Port outbound erred packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.router.installed_routes_ipv4.utilization</td>
		<td>Utilization of router total IPv4 routes is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metric</td>
		<td>equinix.fabric.router.installed_routes_ipv6.utilization</td>
		<td>Utilization of router total IPv6 routes is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.am_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Amsterdam to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.am_{metroCode}.latency</td>
		<td>Metro latency from Amsterdam to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.at_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Atlanta to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.at_{metroCode}.latency</td>
		<td>Metro latency from Atlanta to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ba_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Barcelona to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ba_{metroCode}.latency</td>
		<td>Metro latency from Barcelona to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bg_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Bogota to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bg_{metroCode}.latency</td>
		<td>Metro latency from Bogota to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bl_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Brussels to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bl_{metroCode}.latency</td>
		<td>Metro latency from Brussels to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bo_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Boston to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bo_{metroCode}.latency</td>
		<td>Metro latency from Boston to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bx_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Bordeaux to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bx_{metroCode}.latency</td>
		<td>Metro latency from Bordeaux to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ca_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Canberra to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ca_{metroCode}.latency</td>
		<td>Metro latency from Canberra to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ch_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Chicago to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ch_{metroCode}.latency</td>
		<td>Metro latency from Chicago to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.cl_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Calgary to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.cl_{metroCode}.latency</td>
		<td>Metro latency from Calgary to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.cn_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Chennai to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.cn_{metroCode}.latency</td>
		<td>Metro latency from Chennai to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.cu_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Culpeper to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.cu_{metroCode}.latency</td>
		<td>Metro latency from Culpeper to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.da_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Dallas to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.da_{metroCode}.latency</td>
		<td>Metro latency from Dallas to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.db_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Dublin to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.db_{metroCode}.latency</td>
		<td>Metro latency from Dublin to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.dc_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Ashburn to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.dc_{metroCode}.latency</td>
		<td>Metro latency from Ashburn to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.de_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Denver to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.de_{metroCode}.latency</td>
		<td>Metro latency from Denver to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.dx_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Dubai to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.dx_{metroCode}.latency</td>
		<td>Metro latency from Dubai to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.fr_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Frankfurt to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.fr_{metroCode}.latency</td>
		<td>Metro latency from Frankfurt to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.gv_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Geneva to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.gv_{metroCode}.latency</td>
		<td>Metro latency from Geneva to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.he_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Helsinki to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.he_{metroCode}.latency</td>
		<td>Metro latency from Helsinki to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.hh_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Hamburg to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.hh_{metroCode}.latency</td>
		<td>Metro latency from Hamburg to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.hk_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Hong Kong to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.hk_{metroCode}.latency</td>
		<td>Metro latency from Hong Kong to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ho_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Houston to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ho_{metroCode}.latency</td>
		<td>Metro latency from Houston to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.il_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Istanbul to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.il_{metroCode}.latency</td>
		<td>Metro latency from Istanbul to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.jh_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Johor to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.jh_{metroCode}.latency</td>
		<td>Metro latency from Johor to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.jk_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Jakarta to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.jk_{metroCode}.latency</td>
		<td>Metro latency from Jakarta to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.jn_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Johannesburg to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.jn_{metroCode}.latency</td>
		<td>Metro latency from Johannesburg to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ka_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Kamloops to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ka_{metroCode}.latency</td>
		<td>Metro latency from Kamloops to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.kl_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Kuala Lumpur to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.kl_{metroCode}.latency</td>
		<td>Metro latency from Kuala Lumpur to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.la_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Los Angeles to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.la_{metroCode}.latency</td>
		<td>Metro latency from Los Angeles to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ld_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from London to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ld_{metroCode}.latency</td>
		<td>Metro latency from London to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.lg_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Lagos to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.lg_{metroCode}.latency</td>
		<td>Metro latency from Lagos to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.lm_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Lima to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.lm_{metroCode}.latency</td>
		<td>Metro latency from Lima to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ls_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Lisbon to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ls_{metroCode}.latency</td>
		<td>Metro latency from Lisbon to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ma_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Manchester to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ma_{metroCode}.latency</td>
		<td>Metro latency from Manchester to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mb_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Mumbai to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mb_{metroCode}.latency</td>
		<td>Metro latency from Mumbai to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.md_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Madrid to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.md_{metroCode}.latency</td>
		<td>Metro latency from Madrid to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.me_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Melbourne to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.me_{metroCode}.latency</td>
		<td>Metro latency from Melbourne to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mi_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Miami to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mi_{metroCode}.latency</td>
		<td>Metro latency from Miami to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ml_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Milan to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ml_{metroCode}.latency</td>
		<td>Metro latency from Milan to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mn_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Manila to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mn_{metroCode}.latency</td>
		<td>Metro latency from Manila to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mo_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Monterrey to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mo_{metroCode}.latency</td>
		<td>Metro latency from Monterrey to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mt_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Montreal to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mt_{metroCode}.latency</td>
		<td>Metro latency from Montreal to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mu_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Munich to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mu_{metroCode}.latency</td>
		<td>Metro latency from Munich to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mx_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Mexico City to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mx_{metroCode}.latency</td>
		<td>Metro latency from Mexico City to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ny_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from New York to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ny_{metroCode}.latency</td>
		<td>Metro latency from New York to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.os_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Osaka to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.os_{metroCode}.latency</td>
		<td>Metro latency from Osaka to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ot_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Ottawa to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ot_{metroCode}.latency</td>
		<td>Metro latency from Ottawa to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.pa_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Paris to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.pa_{metroCode}.latency</td>
		<td>Metro latency from Paris to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.pe_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Perth to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.pe_{metroCode}.latency</td>
		<td>Metro latency from Perth to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ph_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Philadelphia to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ph_{metroCode}.latency</td>
		<td>Metro latency from Philadelphia to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.rj_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Rio de Janeiro to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.rj_{metroCode}.latency</td>
		<td>Metro latency from Rio de Janeiro to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.se_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Seattle to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.se_{metroCode}.latency</td>
		<td>Metro latency from Seattle to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sg_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Singapore to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sg_{metroCode}.latency</td>
		<td>Metro latency from Singapore to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sk_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Stockholm to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sk_{metroCode}.latency</td>
		<td>Metro latency from Stockholm to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sl_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Seoul to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sl_{metroCode}.latency</td>
		<td>Metro latency from Seoul to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.so_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Sofia to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.so_{metroCode}.latency</td>
		<td>Metro latency from Sofia to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sp_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Sao Paulo to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sp_{metroCode}.latency</td>
		<td>Metro latency from Sao Paulo to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.st_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Santiago to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.st_{metroCode}.latency</td>
		<td>Metro latency from Santiago to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sv_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Silicon Valley to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sv_{metroCode}.latency</td>
		<td>Metro latency from Silicon Valley to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sy_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Sydney to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sy_{metroCode}.latency</td>
		<td>Metro latency from Sydney to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.tr_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Toronto to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.tr_{metroCode}.latency</td>
		<td>Metro latency from Toronto to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ty_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Tokyo to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ty_{metroCode}.latency</td>
		<td>Metro latency from Tokyo to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.va_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Vancouver to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.va_{metroCode}.latency</td>
		<td>Metro latency from Vancouver to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.wa_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Warsaw to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.wa_{metroCode}.latency</td>
		<td>Metro latency from Warsaw to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.wi_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Winnipeg to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.wi_{metroCode}.latency</td>
		<td>Metro latency from Winnipeg to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.zh_{metroCode}.jitter_avg</td>
		<td>Average metro jitter from Zurich to ${metro} is ${operator} ${operand} microseconds</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.zh_{metroCode}.latency</td>
		<td>Metro latency from Zurich to ${metro} is ${operator} ${operand} milliseconds</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.am_{metroCode}.latency</td>
		<td>Metro latency from Amsterdam to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.at_{metroCode}.latency</td>
		<td>Metro latency from Atlanta to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ba_{metroCode}.latency</td>
		<td>Metro latency from Barcelona to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.bg_{metroCode}.latency</td>
		<td>Metro latency from Bogota to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.bl_{metroCode}.latency</td>
		<td>Metro latency from Brussels to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.bo_{metroCode}.latency</td>
		<td>Metro latency from Boston to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.bx_{metroCode}.latency</td>
		<td>Metro latency from Bordeaux to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ca_{metroCode}.latency</td>
		<td>Metro latency from Canberra to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ch_{metroCode}.latency</td>
		<td>Metro latency from Chicago to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.cl_{metroCode}.latency</td>
		<td>Metro latency from Calgary to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.cu_{metroCode}.latency</td>
		<td>Metro latency from Culpeper to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.da_{metroCode}.latency</td>
		<td>Metro latency from Dallas to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.db_{metroCode}.latency</td>
		<td>Metro latency from Dublin to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.dc_{metroCode}.latency</td>
		<td>Metro latency from Ashburn to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.de_{metroCode}.latency</td>
		<td>Metro latency from Denver to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.dx_{metroCode}.latency</td>
		<td>Metro latency from Dubai to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.fr_{metroCode}.latency</td>
		<td>Metro latency from Frankfurt to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.gv_{metroCode}.latency</td>
		<td>Metro latency from Geneva to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.he_{metroCode}.latency</td>
		<td>Metro latency from Helsinki to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.hh_{metroCode}.latency</td>
		<td>Metro latency from Hamburg to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.hk_{metroCode}.latency</td>
		<td>Metro latency from Hong Kong to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ho_{metroCode}.latency</td>
		<td>Metro latency from Houston to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.il_{metroCode}.latency</td>
		<td>Metro latency from Istanbul to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.jh_{metroCode}.latency</td>
		<td>Metro latency from Johor to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.jk_{metroCode}.latency</td>
		<td>Metro latency from Jakarta to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.jn_{metroCode}.latency</td>
		<td>Metro latency from Johannesburg to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ka_{metroCode}.latency</td>
		<td>Metro latency from Kamloops to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.kl_{metroCode}.latency</td>
		<td>Metro latency from Kuala Lumpur to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.la_{metroCode}.latency</td>
		<td>Metro latency from Los Angeles to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ld_{metroCode}.latency</td>
		<td>Metro latency from London to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.lm_{metroCode}.latency</td>
		<td>Metro latency from Lima to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ls_{metroCode}.latency</td>
		<td>Metro latency from Lisbon to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ma_{metroCode}.latency</td>
		<td>Metro latency from Manchester to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.mb_{metroCode}.latency</td>
		<td>Metro latency from Mumbai to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.md_{metroCode}.latency</td>
		<td>Metro latency from Madrid to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.me_{metroCode}.latency</td>
		<td>Metro latency from Melbourne to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.mi_{metroCode}.latency</td>
		<td>Metro latency from Miami to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ml_{metroCode}.latency</td>
		<td>Metro latency from Milan to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.mo_{metroCode}.latency</td>
		<td>Metro latency from Monterrey to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.mt_{metroCode}.latency</td>
		<td>Metro latency from Montreal to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.mu_{metroCode}.latency</td>
		<td>Metro latency from Munich to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.mx_{metroCode}.latency</td>
		<td>Metro latency from Mexico City to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ny_{metroCode}.latency</td>
		<td>Metro latency from New York to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.os_{metroCode}.latency</td>
		<td>Metro latency from Osaka to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ot_{metroCode}.latency</td>
		<td>Metro latency from Ottawa to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.pa_{metroCode}.latency</td>
		<td>Metro latency from Paris to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.pe_{metroCode}.latency</td>
		<td>Metro latency from Perth to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ph_{metroCode}.latency</td>
		<td>Metro latency from Philadelphia to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.rj_{metroCode}.latency</td>
		<td>Metro latency from Rio de Janeiro to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.se_{metroCode}.latency</td>
		<td>Metro latency from Seattle to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.sg_{metroCode}.latency</td>
		<td>Metro latency from Singapore to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.sk_{metroCode}.latency</td>
		<td>Metro latency from Stockholm to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.sl_{metroCode}.latency</td>
		<td>Metro latency from Seoul to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.so_{metroCode}.latency</td>
		<td>Metro latency from Sofia to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.sp_{metroCode}.latency</td>
		<td>Metro latency from Sao Paulo to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.st_{metroCode}.latency</td>
		<td>Metro latency from Santiago to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.sv_{metroCode}.latency</td>
		<td>Metro latency from Silicon Valley to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.sy_{metroCode}.latency</td>
		<td>Metro latency from Sydney to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.tr_{metroCode}.latency</td>
		<td>Metro latency from Toronto to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ty_{metroCode}.latency</td>
		<td>Metro latency from Tokyo to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.va_{metroCode}.latency</td>
		<td>Metro latency from Vancouver to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.wa_{metroCode}.latency</td>
		<td>Metro latency from Warsaw to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.wi_{metroCode}.latency</td>
		<td>Metro latency from Winnipeg to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.zh_{metroCode}.latency</td>
		<td>Metro latency from Zurich to ${metro} above ${threshold}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Physical Port</td>
		<td>equinix.fabric.physical_port.light_rx_lane{laneNumber}.power</td>
		<td>Light power status is ${color}</td>
		<td>preview</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Physical Port</td>
		<td>equinix.fabric.physical_port.light_tx_lane{laneNumber}.current</td>
		<td>Physical port transmit bias current is ${operator} ${operand} mA</td>
		<td>preview</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Physical Port</td>
		<td>equinix.fabric.physical_port.light_tx_lane{laneNumber}.power</td>
		<td>Light power status is ${color}</td>
		<td>preview</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.bandwidth_rx.usage</td>
		<td>Port inbound bandwidth usage is ${operator} ${operand} bit/s</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.bandwidth_rx.utilization</td>
		<td>Port inbound bandwidth utilization is ${operator} ${operand}%</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.bandwidth_tx.usage</td>
		<td>Port outbound bandwidth usage is ${operator} ${operand} bit/s</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.bandwidth_tx.utilization</td>
		<td>Port outbound bandwidth utilization is ${operator} ${operand}%</td>
		<td>preview</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.packets_dropped_rx.count</td>
		<td>Port inbound dropped packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.packets_dropped_tx.count</td>
		<td>Port outbound dropped packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.packets_erred_rx.count</td>
		<td>Port inbound erred packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.packets_erred_tx.count</td>
		<td>Port outbound erred packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router</td>
		<td>equinix.fabric.router.installed_routes_ipv4.utilization</td>
		<td>Utilization of router total IPv4 routes is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Router</td>
		<td>equinix.fabric.router.installed_routes_ipv6.utilization</td>
		<td>Utilization of router total IPv6 routes is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#brown_event_slo'> <span style='color:brown'>BROWN_EVENT_SLO</span></a></td>
	</tr>
</table>

</details>

<details>
<summary><b>Metrics</b> (232)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>Metric Names</th>
		<th>Description</th>
		<th>Release Status</th>
		<th>SLO Category</th>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_bytes_rx.count</td>
		<td>Application Link egress received bytes count</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_bytes_tx.count</td>
		<td>Application Link egress transmitted bytes count</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_connections_erred.count</td>
		<td>Application Link egress erred connections count</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_connections_retried.count</td>
		<td>Application Link egress retried connections count</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_down.count</td>
		<td>Application Link egress backend down count</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_down.time</td>
		<td>Application Link egress backend downtime in seconds</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_requests_queued.count</td>
		<td>Application Link egress queued requests count</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_requests_queued.time</td>
		<td>Application Link egress average queued request time in seconds</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_requests_redispatched.count</td>
		<td>Application Link egress redispatched requests count</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_responses.latency</td>
		<td>Application Link egress average response latency in seconds</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.egress_responses_erred.count</td>
		<td>Application Link egress erred responses count</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.ingress_bytes_rx.count</td>
		<td>Application Link ingress received bytes count</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.ingress_bytes_tx.count</td>
		<td>Application Link ingress transmitted bytes count</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.ingress_requests_erred.count</td>
		<td>Application Link ingress erred requests count</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>App Connect</td>
		<td>equinix.fabric.app_link.ingress_sessions.rate</td>
		<td>Application Link ingress sessions rate in sessions/sec</td>
		<td>preview</td>
		<td><a href='#blue_metric_slo'> <span style='color:blue'>BLUE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.bandwidth_rx.usage</td>
		<td>Connection inbound bandwidth usage in bit/sec</td>
		<td>released</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.bandwidth_rx.utilization</td>
		<td>Connection inbound bandwidth utilization in %</td>
		<td>preview</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.bandwidth_tx.usage</td>
		<td>Connection outbound bandwidth usage in bit/sec</td>
		<td>released</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.bandwidth_tx.utilization</td>
		<td>Connection outbound bandwidth utilization in %</td>
		<td>preview</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.packets_dropped_rx_aside_rateexceeded.count</td>
		<td>Connection A side inbound dropped packets count</td>
		<td>released</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.packets_dropped_rx_zside_rateexceeded.count</td>
		<td>Connection Z side inbound dropped packets count</td>
		<td>released</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.packets_dropped_tx_aside_rateexceeded.count</td>
		<td>Connection A side outbound dropped packets count</td>
		<td>released</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Connection</td>
		<td>equinix.fabric.connection.packets_dropped_tx_zside_rateexceeded.count</td>
		<td>Connection Z side outbound dropped packets count</td>
		<td>released</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.am_{metroCode}.jitter_avg</td>
		<td>Amsterdam to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.am_{metroCode}.latency</td>
		<td>Amsterdam to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.at_{metroCode}.jitter_avg</td>
		<td>Atlanta to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.at_{metroCode}.latency</td>
		<td>Atlanta to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ba_{metroCode}.jitter_avg</td>
		<td>Barcelona to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ba_{metroCode}.latency</td>
		<td>Barcelona to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bg_{metroCode}.jitter_avg</td>
		<td>Bogota to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bg_{metroCode}.latency</td>
		<td>Bogota to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bl_{metroCode}.jitter_avg</td>
		<td>Brussels to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bl_{metroCode}.latency</td>
		<td>Brussels to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bo_{metroCode}.jitter_avg</td>
		<td>Boston to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bo_{metroCode}.latency</td>
		<td>Boston to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bx_{metroCode}.jitter_avg</td>
		<td>Bordeaux to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.bx_{metroCode}.latency</td>
		<td>Bordeaux to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ca_{metroCode}.jitter_avg</td>
		<td>Canberra to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ca_{metroCode}.latency</td>
		<td>Canberra to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ch_{metroCode}.jitter_avg</td>
		<td>Chicago to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ch_{metroCode}.latency</td>
		<td>Chicago to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.cl_{metroCode}.jitter_avg</td>
		<td>Calgary to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.cl_{metroCode}.latency</td>
		<td>Calgary to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.cn_{metroCode}.jitter_avg</td>
		<td>Chennai to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.cn_{metroCode}.latency</td>
		<td>Chennai to ${metro} intermetro latency, average in milliseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.cu_{metroCode}.jitter_avg</td>
		<td>Culpeper to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.cu_{metroCode}.latency</td>
		<td>Culpeper to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.da_{metroCode}.jitter_avg</td>
		<td>Dallas to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.da_{metroCode}.latency</td>
		<td>Dallas to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.db_{metroCode}.jitter_avg</td>
		<td>Dublin to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.db_{metroCode}.latency</td>
		<td>Dublin to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.dc_{metroCode}.jitter_avg</td>
		<td>Ashburn to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.dc_{metroCode}.latency</td>
		<td>Ashburn to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.de_{metroCode}.jitter_avg</td>
		<td>Denver to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.de_{metroCode}.latency</td>
		<td>Denver to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.dx_{metroCode}.jitter_avg</td>
		<td>Dubai to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.dx_{metroCode}.latency</td>
		<td>Dubai to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.fr_{metroCode}.jitter_avg</td>
		<td>Frankfurt to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.fr_{metroCode}.latency</td>
		<td>Frankfurt to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.gv_{metroCode}.jitter_avg</td>
		<td>Geneva to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.gv_{metroCode}.latency</td>
		<td>Geneva to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.he_{metroCode}.jitter_avg</td>
		<td>Helsinki to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.he_{metroCode}.latency</td>
		<td>Helsinki to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.hh_{metroCode}.jitter_avg</td>
		<td>Hamburg to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.hh_{metroCode}.latency</td>
		<td>Hamburg to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.hk_{metroCode}.jitter_avg</td>
		<td>Hong Kong to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.hk_{metroCode}.latency</td>
		<td>Hong Kong to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ho_{metroCode}.jitter_avg</td>
		<td>Houston to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ho_{metroCode}.latency</td>
		<td>Houston to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.il_{metroCode}.jitter_avg</td>
		<td>Istanbul to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.il_{metroCode}.latency</td>
		<td>Istanbul to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.jh_{metroCode}.jitter_avg</td>
		<td>Johor to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.jh_{metroCode}.latency</td>
		<td>Johor to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.jk_{metroCode}.jitter_avg</td>
		<td>Jakarta to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.jk_{metroCode}.latency</td>
		<td>Jakarta to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.jn_{metroCode}.jitter_avg</td>
		<td>Johannesburg to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.jn_{metroCode}.latency</td>
		<td>Johannesburg to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ka_{metroCode}.jitter_avg</td>
		<td>Kamloops to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ka_{metroCode}.latency</td>
		<td>Kamloops to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.kl_{metroCode}.jitter_avg</td>
		<td>Kuala Lumpur to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.kl_{metroCode}.latency</td>
		<td>Kuala Lumpur to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.la_{metroCode}.jitter_avg</td>
		<td>Los Angeles to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.la_{metroCode}.latency</td>
		<td>Los Angeles to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ld_{metroCode}.jitter_avg</td>
		<td>London to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ld_{metroCode}.latency</td>
		<td>London to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.lg_{metroCode}.jitter_avg</td>
		<td>Lagos to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.lg_{metroCode}.latency</td>
		<td>Lagos to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.lm_{metroCode}.jitter_avg</td>
		<td>Lima to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.lm_{metroCode}.latency</td>
		<td>Lima to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ls_{metroCode}.jitter_avg</td>
		<td>Lisbon to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ls_{metroCode}.latency</td>
		<td>Lisbon to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ma_{metroCode}.jitter_avg</td>
		<td>Manchester to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ma_{metroCode}.latency</td>
		<td>Manchester to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mb_{metroCode}.jitter_avg</td>
		<td>Mumbai to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mb_{metroCode}.latency</td>
		<td>Mumbai to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.md_{metroCode}.jitter_avg</td>
		<td>Madrid to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.md_{metroCode}.latency</td>
		<td>Madrid to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.me_{metroCode}.jitter_avg</td>
		<td>Melbourne to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.me_{metroCode}.latency</td>
		<td>Melbourne to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mi_{metroCode}.jitter_avg</td>
		<td>Miami to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mi_{metroCode}.latency</td>
		<td>Miami to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ml_{metroCode}.jitter_avg</td>
		<td>Milan to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ml_{metroCode}.latency</td>
		<td>Milan to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mn_{metroCode}.jitter_avg</td>
		<td>Manila to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mn_{metroCode}.latency</td>
		<td>Manila to ${metro} intermetro latency, average in milliseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mo_{metroCode}.jitter_avg</td>
		<td>Monterrey to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mo_{metroCode}.latency</td>
		<td>Monterrey to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mt_{metroCode}.jitter_avg</td>
		<td>Montreal to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mt_{metroCode}.latency</td>
		<td>Montreal to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mu_{metroCode}.jitter_avg</td>
		<td>Munich to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mu_{metroCode}.latency</td>
		<td>Munich to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mx_{metroCode}.jitter_avg</td>
		<td>Mexico City to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.mx_{metroCode}.latency</td>
		<td>Mexico City to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ny_{metroCode}.jitter_avg</td>
		<td>New York to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ny_{metroCode}.latency</td>
		<td>New York to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.os_{metroCode}.jitter_avg</td>
		<td>Osaka to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.os_{metroCode}.latency</td>
		<td>Osaka to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ot_{metroCode}.jitter_avg</td>
		<td>Ottawa to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ot_{metroCode}.latency</td>
		<td>Ottawa to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.pa_{metroCode}.jitter_avg</td>
		<td>Paris to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.pa_{metroCode}.latency</td>
		<td>Paris to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.pe_{metroCode}.jitter_avg</td>
		<td>Perth to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.pe_{metroCode}.latency</td>
		<td>Perth to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ph_{metroCode}.jitter_avg</td>
		<td>Philadelphia to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ph_{metroCode}.latency</td>
		<td>Philadelphia to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.rj_{metroCode}.jitter_avg</td>
		<td>Rio de Janeiro to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.rj_{metroCode}.latency</td>
		<td>Rio de Janeiro to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.se_{metroCode}.jitter_avg</td>
		<td>Seattle to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.se_{metroCode}.latency</td>
		<td>Seattle to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sg_{metroCode}.jitter_avg</td>
		<td>Singapore to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sg_{metroCode}.latency</td>
		<td>Singapore to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sk_{metroCode}.jitter_avg</td>
		<td>Stockholm to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sk_{metroCode}.latency</td>
		<td>Stockholm to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sl_{metroCode}.jitter_avg</td>
		<td>Seoul to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sl_{metroCode}.latency</td>
		<td>Seoul to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.so_{metroCode}.jitter_avg</td>
		<td>Sofia to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.so_{metroCode}.latency</td>
		<td>Sofia to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sp_{metroCode}.jitter_avg</td>
		<td>Sao Paulo to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sp_{metroCode}.latency</td>
		<td>Sao Paulo to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.st_{metroCode}.jitter_avg</td>
		<td>Santiago to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.st_{metroCode}.latency</td>
		<td>Santiago to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sv_{metroCode}.jitter_avg</td>
		<td>Silicon Valley to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sv_{metroCode}.latency</td>
		<td>Silicon Valley to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sy_{metroCode}.jitter_avg</td>
		<td>Sydney to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.sy_{metroCode}.latency</td>
		<td>Sydney to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.tr_{metroCode}.jitter_avg</td>
		<td>Toronto to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.tr_{metroCode}.latency</td>
		<td>Toronto to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ty_{metroCode}.jitter_avg</td>
		<td>Tokyo to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.ty_{metroCode}.latency</td>
		<td>Tokyo to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.va_{metroCode}.jitter_avg</td>
		<td>Vancouver to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.va_{metroCode}.latency</td>
		<td>Vancouver to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.wa_{metroCode}.jitter_avg</td>
		<td>Warsaw to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.wa_{metroCode}.latency</td>
		<td>Warsaw to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.wi_{metroCode}.jitter_avg</td>
		<td>Winnipeg to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.wi_{metroCode}.latency</td>
		<td>Winnipeg to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.zh_{metroCode}.jitter_avg</td>
		<td>Zurich to ${metro} intermetro average jitter in microseconds</td>
		<td>preview</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro</td>
		<td>equinix.fabric.metro.zh_{metroCode}.latency</td>
		<td>Zurich to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.am_{metroCode}.latency</td>
		<td>Amsterdam to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.at_{metroCode}.latency</td>
		<td>Atlanta to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ba_{metroCode}.latency</td>
		<td>Barcelona to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.bg_{metroCode}.latency</td>
		<td>Bogota to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.bl_{metroCode}.latency</td>
		<td>Brussels to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.bo_{metroCode}.latency</td>
		<td>Boston to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.bx_{metroCode}.latency</td>
		<td>Bordeaux to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ca_{metroCode}.latency</td>
		<td>Canberra to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ch_{metroCode}.latency</td>
		<td>Chicago to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.cl_{metroCode}.latency</td>
		<td>Calgary to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.cu_{metroCode}.latency</td>
		<td>Culpeper to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.da_{metroCode}.latency</td>
		<td>Dallas to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.db_{metroCode}.latency</td>
		<td>Dublin to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.dc_{metroCode}.latency</td>
		<td>Ashburn to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.de_{metroCode}.latency</td>
		<td>Denver to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.dx_{metroCode}.latency</td>
		<td>Dubai to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.fr_{metroCode}.latency</td>
		<td>Frankfurt to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.gv_{metroCode}.latency</td>
		<td>Geneva to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.he_{metroCode}.latency</td>
		<td>Helsinki to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.hh_{metroCode}.latency</td>
		<td>Hamburg to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.hk_{metroCode}.latency</td>
		<td>Hong Kong to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ho_{metroCode}.latency</td>
		<td>Houston to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.il_{metroCode}.latency</td>
		<td>Istanbul to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.jh_{metroCode}.latency</td>
		<td>Johor to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.jk_{metroCode}.latency</td>
		<td>Jakarta to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.jn_{metroCode}.latency</td>
		<td>Johannesburg to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ka_{metroCode}.latency</td>
		<td>Kamloops to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.kl_{metroCode}.latency</td>
		<td>Kuala Lumpur to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.la_{metroCode}.latency</td>
		<td>Los Angeles to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ld_{metroCode}.latency</td>
		<td>London to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.lm_{metroCode}.latency</td>
		<td>Lima to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ls_{metroCode}.latency</td>
		<td>Lisbon to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ma_{metroCode}.latency</td>
		<td>Manchester to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.mb_{metroCode}.latency</td>
		<td>Mumbai to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.md_{metroCode}.latency</td>
		<td>Madrid to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.me_{metroCode}.latency</td>
		<td>Melbourne to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.mi_{metroCode}.latency</td>
		<td>Miami to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ml_{metroCode}.latency</td>
		<td>Milan to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.mo_{metroCode}.latency</td>
		<td>Monterrey to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.mt_{metroCode}.latency</td>
		<td>Montreal to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.mu_{metroCode}.latency</td>
		<td>Munich to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.mx_{metroCode}.latency</td>
		<td>Mexico City to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ny_{metroCode}.latency</td>
		<td>New York to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.os_{metroCode}.latency</td>
		<td>Osaka to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ot_{metroCode}.latency</td>
		<td>Ottawa to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.pa_{metroCode}.latency</td>
		<td>Paris to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.pe_{metroCode}.latency</td>
		<td>Perth to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ph_{metroCode}.latency</td>
		<td>Philadelphia to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.rj_{metroCode}.latency</td>
		<td>Rio de Janeiro to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.se_{metroCode}.latency</td>
		<td>Seattle to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.sg_{metroCode}.latency</td>
		<td>Singapore to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.sk_{metroCode}.latency</td>
		<td>Stockholm to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.sl_{metroCode}.latency</td>
		<td>Seoul to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.so_{metroCode}.latency</td>
		<td>Sofia to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.sp_{metroCode}.latency</td>
		<td>Sao Paulo to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.st_{metroCode}.latency</td>
		<td>Santiago to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.sv_{metroCode}.latency</td>
		<td>Silicon Valley to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.sy_{metroCode}.latency</td>
		<td>Sydney to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.tr_{metroCode}.latency</td>
		<td>Toronto to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.ty_{metroCode}.latency</td>
		<td>Tokyo to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.va_{metroCode}.latency</td>
		<td>Vancouver to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.wa_{metroCode}.latency</td>
		<td>Warsaw to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.wi_{metroCode}.latency</td>
		<td>Winnipeg to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Metro Latency (Deprecated)</td>
		<td>equinix.fabric.metro.zh_{metroCode}.latency</td>
		<td>Zurich to ${metro} intermetro latency, average in milliseconds</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Phyiscal Port</td>
		<td>equinix.fabric.physical_port.light_rx_lane{laneNumber}.power</td>
		<td>Physical port per-lane received optical power in dBm</td>
		<td>preview</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Phyiscal Port</td>
		<td>equinix.fabric.physical_port.light_tx_lane{laneNumber}.current</td>
		<td>Physical port per-lane transmit bias current in mA</td>
		<td>preview</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Phyiscal Port</td>
		<td>equinix.fabric.physical_port.light_tx_lane{laneNumber}.power</td>
		<td>Physical port per-lane transmit optical power in dBm</td>
		<td>preview</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.bandwidth_rx.usage</td>
		<td>Port inbound bandwidth usage in bit/sec</td>
		<td>released</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.bandwidth_rx.utilization</td>
		<td>Port inbound bandwidth utilization in %</td>
		<td>preview</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.bandwidth_tx.usage</td>
		<td>Port outbound bandwidth usage in bit/sec</td>
		<td>released</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.bandwidth_tx.utilization</td>
		<td>Port outbound bandwidth utilization in %</td>
		<td>preview</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.packets_dropped_rx.count</td>
		<td>Port inbound dropped packets count</td>
		<td>released</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.packets_dropped_tx.count</td>
		<td>Port outbound dropped packets count</td>
		<td>released</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.packets_erred_rx.count</td>
		<td>Port inbound erred packets count</td>
		<td>released</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Port</td>
		<td>equinix.fabric.port.packets_erred_tx.count</td>
		<td>Port outbound erred packets count</td>
		<td>released</td>
		<td><a href='#purple_metric_slo'> <span style='color:purple'>PURPLE_METRIC_SLO</span></a></td>
	</tr>
</table>

</details>


---
### Equinix Iam
<details>
<summary><b>Schemas</b> (2)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>DataSchema</th>
		<th>Data Type</th>
	</tr>
	<tr>
		<td>Action Authorized</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/iam/v2/ActionAuthorizedEvent.json'>JSON</a></td>
		<td><code>equinix.iam.v2.ActionAuthorizedEvent</code></td>
	</tr>
	<tr>
		<td>Token Issued</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/iam/v2/TokenIssuedEvent.json'>JSON</a></td>
		<td><code>equinix.iam.v2.TokenIssuedEvent</code></td>
	</tr>
</table>

</details>

<details>
<summary><b>Events</b> (2)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>Cloud Event Types</th>
		<th>Description</th>
		<th>Release Status</th>
		<th>SLO Category</th>
	</tr>
	<tr>
		<td>Action Authorized</td>
		<td>equinix.iam.principal.action.authorized</td>
		<td>Action ${action_id} authorized for principal ${principal_id}</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Token Issued</td>
		<td>equinix.iam.principal.token.issued</td>
		<td>Access token issued to principal ${principal_id}</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
</table>

</details>




---
### Equinix Identity
<details>
<summary><b>Schemas</b> (3)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>DataSchema</th>
		<th>Data Type</th>
	</tr>
	<tr>
		<td>User Authentication</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/identity/v2/UserAuthenticationEvent.json'>JSON</a></td>
		<td><code>equinix.identity.v2.UserAuthenticationEvent</code></td>
	</tr>
	<tr>
		<td>User Email Changed</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/identity/v2/UserEmailChangedEvent.json'>JSON</a></td>
		<td><code>equinix.identity.v2.UserEmailChangedEvent</code></td>
	</tr>
	<tr>
		<td>User Org Linkage</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/identity/v2/UserOrgLinkageEvent.json'>JSON</a></td>
		<td><code>equinix.identity.v2.UserOrgLinkageEvent</code></td>
	</tr>
</table>

</details>

<details>
<summary><b>Events</b> (5)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>Cloud Event Types</th>
		<th>Description</th>
		<th>Release Status</th>
		<th>SLO Category</th>
	</tr>
	<tr>
		<td>User Authentication</td>
		<td>equinix.identity.user.activity.logged_in</td>
		<td>User loggedIn event</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>User Authentication</td>
		<td>equinix.identity.user.activity.logged_out</td>
		<td>User loggedOut event</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>User Email Changed</td>
		<td>equinix.identity.user.email.changed</td>
		<td>User changed email address</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>User Org Linkage</td>
		<td>equinix.identity.organization.user.added</td>
		<td>User added to org event</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>User Org Linkage</td>
		<td>equinix.identity.organization.user.removed</td>
		<td>User removed from org event</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
</table>

</details>




---
### Equinix Network
<details>
<summary><b>Schemas</b> (1)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>DataSchema</th>
		<th>Data Type</th>
	</tr>
	<tr>
		<td>Notification</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/network/v2/NotificationEvent.json'>JSON</a></td>
		<td><code>equinix.network.v2.NotificationEvent</code></td>
	</tr>
</table>

</details>

<details>
<summary><b>Events</b> (12)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>Cloud Event Types</th>
		<th>Description</th>
		<th>Release Status</th>
		<th>SLO Category</th>
	</tr>
	<tr>
		<td>Notification</td>
		<td>equinix.network.maintenance.state.cancelled</td>
		<td>Network maintenance state changed to cancelled</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Notification</td>
		<td>equinix.network.maintenance.state.completed</td>
		<td>Network maintenance state changed to completed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Notification</td>
		<td>equinix.network.maintenance.state.confirmed</td>
		<td>Network maintenance state changed to confirmed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Notification</td>
		<td>equinix.network.maintenance.state.extended</td>
		<td>Network maintenance state changed to extended</td>
		<td>released</td>
		<td>-</td>
	</tr>
	<tr>
		<td>Notification</td>
		<td>equinix.network.maintenance.state.in_progress</td>
		<td>Network maintenance state changed to in_progress</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Notification</td>
		<td>equinix.network.maintenance.state.rescheduled</td>
		<td>Network maintenance state changed to rescheduled</td>
		<td>released</td>
		<td>-</td>
	</tr>
	<tr>
		<td>Notification</td>
		<td>equinix.network.repair.state.cancelled</td>
		<td>Network repair state changed to cancelled</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Notification</td>
		<td>equinix.network.repair.state.completed</td>
		<td>Network repair state changed to completed</td>
		<td>preview</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Notification</td>
		<td>equinix.network.repair.state.confirmed</td>
		<td>Network repair state changed to confirmed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Notification</td>
		<td>equinix.network.repair.state.in_progress</td>
		<td>Network repair state changed to in_progress</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Notification</td>
		<td>equinix.network.repair.state.rescheduled</td>
		<td>Network repair state changed to rescheduled</td>
		<td>released</td>
		<td>-</td>
	</tr>
	<tr>
		<td>Notification</td>
		<td>equinix.network.repair.state.resolved</td>
		<td>Network repair state changed to resolved</td>
		<td>released</td>
		<td>-</td>
	</tr>
</table>

</details>




---
### Equinix Network Edge
<details>
<summary><b>Schemas</b> (5)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>DataSchema</th>
		<th>Data Type</th>
	</tr>
	<tr>
		<td>Acl</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/network_edge/v2/AclEventData.json'>JSON</a></td>
		<td><code>equinix.network_edge.v2.AclEventData</code></td>
	</tr>
	<tr>
		<td>Device</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/network_edge/v2/DeviceEventData.json'>JSON</a></td>
		<td><code>equinix.network_edge.v2.DeviceEventData</code></td>
	</tr>
	<tr>
		<td>Device Interface</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/network_edge/v2/DeviceInterfaceMetric.json'>JSON</a></td>
		<td><code>equinix.network_edge.v2.DeviceInterfaceMetric</code></td>
	</tr>
	<tr>
		<td>Device Interface</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/network_edge/v2/DeviceInterfaceMetricAlert.json'>JSON</a></td>
		<td><code>equinix.network_edge.v2.DeviceInterfaceMetricAlert</code></td>
	</tr>
	<tr>
		<td>Devicelinkgroup</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/network_edge/v2/DevicelinkgroupEventData.json'>JSON</a></td>
		<td><code>equinix.network_edge.v2.DevicelinkgroupEventData</code></td>
	</tr>
</table>

</details>

<details>
<summary><b>Events</b> (16)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>Cloud Event Types</th>
		<th>Description</th>
		<th>Release Status</th>
		<th>SLO Category</th>
	</tr>
	<tr>
		<td>Acl</td>
		<td>equinix.network_edge.acl.state.created</td>
		<td>Network edge acl is created</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Acl</td>
		<td>equinix.network_edge.acl.state.deleted</td>
		<td>Network edge acl is deleted</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device</td>
		<td>equinix.network_edge.device.acl.updated</td>
		<td>Network edge acl is updated</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device</td>
		<td>equinix.network_edge.device.attribute.changed</td>
		<td>Network edge device attributes updated</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device</td>
		<td>equinix.network_edge.device.reboot.completed</td>
		<td>Network edge device reboot completed</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device</td>
		<td>equinix.network_edge.device.reboot.started</td>
		<td>Network edge device reboot started</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device</td>
		<td>equinix.network_edge.device.state.cancelled</td>
		<td>Network edge device order cancelled</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device</td>
		<td>equinix.network_edge.device.state.created</td>
		<td>Network edge device created</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device</td>
		<td>equinix.network_edge.device.state.deleted</td>
		<td>Network edge device deleted</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device</td>
		<td>equinix.network_edge.device.state.provisioned</td>
		<td>Network edge device is provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device</td>
		<td>equinix.network_edge.device.state.provisioning</td>
		<td>Network edge device is provisioning</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Devicelinkgroup</td>
		<td>equinix.network_edge.devicelinkgroup.state.created</td>
		<td>Network edge device link group is created</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Devicelinkgroup</td>
		<td>equinix.network_edge.devicelinkgroup.state.deleted</td>
		<td>Network edge device link group is deleted</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Devicelinkgroup</td>
		<td>equinix.network_edge.devicelinkgroup.state.deprovisioned</td>
		<td>Network edge device link group is deprovisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Devicelinkgroup</td>
		<td>equinix.network_edge.devicelinkgroup.state.provisioned</td>
		<td>Network edge device link group is provisioned</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Devicelinkgroup</td>
		<td>equinix.network_edge.devicelinkgroup.state.updated</td>
		<td>Network edge device link group is updated</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
</table>

</details>

<details>
<summary><b>Alerts</b> (6)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>Cloud Event Types</th>
		<th>Description</th>
		<th>Release Status</th>
		<th>SLO Category</th>
	</tr>
	<tr>
		<td>Device Interface</td>
		<td>equinix.network_edge.device_interface.bandwidth_rx.usage</td>
		<td>Device interface inbound bandwidth usage is ${operator} ${operand} bit/s</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device Interface</td>
		<td>equinix.network_edge.device_interface.bandwidth_tx.usage</td>
		<td>Device interface outbound bandwidth usage is ${operator} ${operand} bit/s</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device Interface</td>
		<td>equinix.network_edge.device_interface.packets_dropped_rx.count</td>
		<td>Device interface inbound dropped packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device Interface</td>
		<td>equinix.network_edge.device_interface.packets_dropped_tx.count</td>
		<td>Device interface outbound dropped packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device Interface</td>
		<td>equinix.network_edge.device_interface.packets_erred_rx.count</td>
		<td>Device interface inbound erred packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device Interface</td>
		<td>equinix.network_edge.device_interface.packets_erred_tx.count</td>
		<td>Device interface outbound erred packets count is ${operator} ${operand}</td>
		<td>released</td>
		<td><a href='#blue_alert_slo'> <span style='color:blue'>BLUE_ALERT_SLO</span></a></td>
	</tr>
</table>

</details>

<details>
<summary><b>Metrics</b> (6)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>Metric Names</th>
		<th>Description</th>
		<th>Release Status</th>
		<th>SLO Category</th>
	</tr>
	<tr>
		<td>Device Interface</td>
		<td>equinix.network_edge.device_interface.bandwidth_rx.usage</td>
		<td>Device interface inbound bandwidth usage in bit/sec</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device Interface</td>
		<td>equinix.network_edge.device_interface.bandwidth_tx.usage</td>
		<td>Device interface outbound bandwidth usage in bit/sec</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device Interface</td>
		<td>equinix.network_edge.device_interface.packets_dropped_rx.count</td>
		<td>Device interface inbound dropped packets count</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device Interface</td>
		<td>equinix.network_edge.device_interface.packets_dropped_tx.count</td>
		<td>Device interface outbound dropped packets count</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device Interface</td>
		<td>equinix.network_edge.device_interface.packets_erred_rx.count</td>
		<td>Device interface inbound erred packets count</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
	<tr>
		<td>Device Interface</td>
		<td>equinix.network_edge.device_interface.packets_erred_tx.count</td>
		<td>Device interface outbound erred packets count</td>
		<td>released</td>
		<td><a href='#brown_metric_slo'> <span style='color:brown'>BROWN_METRIC_SLO</span></a></td>
	</tr>
</table>

</details>


---
### Equinix Resource Manager
<details>
<summary><b>Schemas</b> (1)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>DataSchema</th>
		<th>Data Type</th>
	</tr>
	<tr>
		<td>Resource Manager</td>
		<td><a href='https://equinix.github.io/equinix-cloudevents/jsonschema/equinix/resource_manager/v2/ResourceManagerEventData.json'>JSON</a></td>
		<td><code>equinix.resource_manager.v2.ResourceManagerEventData</code></td>
	</tr>
</table>

</details>

<details>
<summary><b>Events</b> (6)</summary>

<table>
	<tr>
		<th>Product</th>
		<th>Cloud Event Types</th>
		<th>Description</th>
		<th>Release Status</th>
		<th>SLO Category</th>
	</tr>
	<tr>
		<td>Resource Manager</td>
		<td>equinix.resource_manager.organization.state.created</td>
		<td>Organization created event.</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Resource Manager</td>
		<td>equinix.resource_manager.organization.state.deleted</td>
		<td>Organization deleted event.</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Resource Manager</td>
		<td>equinix.resource_manager.organization.state.updated</td>
		<td>Organization updated event.</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Resource Manager</td>
		<td>equinix.resource_manager.project.state.created</td>
		<td>Project created event.</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Resource Manager</td>
		<td>equinix.resource_manager.project.state.deleted</td>
		<td>Project deleted event.</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
	<tr>
		<td>Resource Manager</td>
		<td>equinix.resource_manager.project.state.updated</td>
		<td>Project updated event.</td>
		<td>released</td>
		<td><a href='#blue_event_slo'> <span style='color:blue'>BLUE_EVENT_SLO</span></a></td>
	</tr>
</table>

</details>




<!-- CATALOG_GENERATION_END -->