class Helper:
    def create_form_dict(self,model, data: dict):
        passfields = getattr(model, "fillable", [])
        data = {key: value for key, value in data.items() if key in passfields}
        return model(**data)