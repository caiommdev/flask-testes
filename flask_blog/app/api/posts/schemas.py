from marshmallow import Schema, fields, validate


class PostCreateSchema(Schema):
    title = fields.String(required=True, validate=validate.Length(min=1, max=200))
    body = fields.String(required=True, validate=validate.Length(min=1))


class PostResponseSchema(Schema):
    id = fields.Int(dump_only=True)
    title = fields.String(dump_only=True)
    body = fields.String(dump_only=True)
    author_id = fields.Int(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)
