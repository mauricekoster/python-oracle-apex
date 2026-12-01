from ..objects import *
from . import RuleNotImplemented


class ComputationVisitor:
    def visit_computation(self, node, visited_children):
        component_id = visited_children[2]
        body_parts = visited_children[6]
        if type(component_id) is list:
            component_id = component_id[0][1]
        else:
            component_id = None

        computation = Computation(component_id, variant='computation')
        for item in body_parts:
            if type(item) is tuple:
                if type(item[1]) is dict:
                    computation.add_group(item[0], item[1])
                elif isinstance(item[1], ApexGroup):
                    computation.add_group(item[0], item[1])
                else:
                    computation.add_property(item[0], item[1])
            elif item is None:
                continue
            else: # pragma: no cover
                raise RuleNotImplemented(f"unprocessed: {item}")
        return computation

    def visit_computation_body_line(self, node, visited_children):
        return visited_children[0]

    def visit_computation_direct_property_line(self, node, visited_children):
        return visited_children[1]

    def visit_computation_direct_property(self, node, visited_children):
        v = visited_children
        title, _, _, value = v
        return (title.text, value)

    def visit_computation_group_block(self, node, visited_children):
        return visited_children[0]

    def visit_computation_execution(self, node, visited_children):
        parts = visited_children[5]
        d = {}
        for item in parts:
            if type(item) is tuple:
                d[item[0]] = item[1]
            else: # pragma: no cover
                raise RuleNotImplemented()
        return ('execution', ComputationExecution(d) )
    
    def visit_computation_execution_property_line(self, node, visited_children):
        return visited_children[1]

    def visit_computation_execution_property(self, node, visited_children):
        v = visited_children[0]
        match v[0].text:
            case 'sequence':
                return (v[0].text, v[3])
            case 'point':
                return (v[0].text, v[3][0].text)
            case _: # pragma: no cover
                raise RuleNotImplemented(f"rule: {node.expr_name}   text: '{node.text}'")

    def visit_computation_computation(self, node, visited_children):
        parts = visited_children[5]
        d = {}
        for item in parts:
            if type(item) is tuple:
                d[item[0]] = item[1]
            else: # pragma: no cover
                raise RuleNotImplemented()
        return ('computation', ComputationComputation(d) )
    
    def visit_computation_computation_property_line(self, node, visited_children):
        return visited_children[1]

    def visit_computation_computation_property(self, node, visited_children):
        v = visited_children[0]
        match v[0].text:
            case 'staticValue' | 'sqlQuery':
                return (v[0].text, v[3])
            case 'type':
                return (v[0].text, v[3][0].text)
            case _: # pragma: no cover
                raise RuleNotImplemented(f"rule: {node.expr_name}   text: '{node.text}'")  

    def visit_computation_server_side_condition(self, node, visited_children):
        parts = visited_children[5]
        d = {}
        for item in parts:
            if type(item) is tuple:
                d[item[0]] = item[1]
            else: # pragma: no cover
                raise RuleNotImplemented()
        return ('serverSideCondition', ComputationServerSideCondition(d))
    
    def visit_computation_server_side_condition_property_line(self, node, visited_children):
        return visited_children[1]
    
    def visit_computation_server_side_condition_property(self, node, visited_children):
        v = visited_children[0]
        match v[0].text:
            case 'type' | 'value' | 'item':
                return (v[0].text, v[3])
            #case '':
            #    return (v[0].text, v[3][0].text)
            case _: # pragma: no cover
                raise RuleNotImplemented(f"rule: {node.expr_name}   text: '{node.text}'")

    def visit_computation_security(self, node, visited_children):
        parts = visited_children[5]
        d = {}
        for item in parts:
            if type(item) is tuple:
                d[item[0]] = item[1]
            else: # pragma: no cover
                raise RuleNotImplemented()
        return ('security', ComputationSecurity(d))
    
    def visit_computation_security_property_line(self, node, visited_children):
        return visited_children[1]
    
    def visit_computation_security_property(self, node, visited_children):
        v = visited_children
        match v[0].text:
            case 'authorizationScheme':
                return (v[0].text, v[3])
            #case '':
            #    return (v[0].text, v[3][0].text)
            case _: # pragma: no cover
                raise RuleNotImplemented(f"rule: {node.expr_name}   text: '{node.text}'")